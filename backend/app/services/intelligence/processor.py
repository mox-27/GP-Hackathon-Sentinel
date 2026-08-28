import asyncio
import logging
import time
import uuid
from datetime import datetime, timezone
from typing import Dict, Any

from app.core.database import AsyncSessionLocal
from app.repositories.event import EventRepository
from app.repositories.investigation import InvestigationRepository
from app.models.event import VehicleObservation, IntelligenceEvent
from app.services.intelligence.deduplicator import Deduplicator
from app.services.intelligence.correlation import CrossCameraCorrelator

logger = logging.getLogger("sentinel.intelligence.processor")

class EventProcessor:
    def __init__(self):
        self.queue: asyncio.Queue = asyncio.Queue()
        self.repo = EventRepository(AsyncSessionLocal)
        self.deduplicator = Deduplicator()
        self.correlator = CrossCameraCorrelator()
        self._running = False
        self._task = None

    def start(self):
        if not self._running:
            self._running = True
            self._task = asyncio.create_task(self._process_loop())
            logger.info("Intelligence Event Processor started.")

    def stop(self):
        self._running = False
        if self._task:
            self._task.cancel()
            
    async def dispatch(self, observation_data: Dict[str, Any]):
        """Called by AIProcessor to queue an ANPR observation for intelligence analysis."""
        await self.queue.put(observation_data)

    async def _process_loop(self):
        while self._running:
            try:
                obs_data = await self.queue.get()
                await self._handle_observation(obs_data)
                self.queue.task_done()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Error processing intelligence event: {e}")

    async def _handle_observation(self, data: Dict[str, Any]):
        current_time = time.time()
        track_id = data.get("track_id")
        plate = data.get("plate_text")
        confidence = data.get("plate_confidence", 0.0)
        camera_id = data.get("camera_id")
        
        # 1. Normalize observation (store the raw history)
        obs_id = str(uuid.uuid4())
        dt_now = datetime.now(timezone.utc)
        
        db_obs = VehicleObservation(
            observation_id=obs_id,
            camera_id=camera_id,
            stream_session_id=data.get("stream_session_id"),
            track_id=track_id,
            timestamp=dt_now,
            vehicle_class=data.get("class_name", "unknown"),
            plate=plate,
            normalized_plate=plate.upper() if plate else None,
            detection_confidence=data.get("detection_confidence", 0.0),
            plate_detection_confidence=data.get("plate_detection_confidence", 0.0),
            ocr_confidence=confidence,
            association_confidence=1.0
        )
        await self.repo.save_observation(db_obs)
        
        if not plate:
            return
            
        normalized = db_obs.normalized_plate
            
        # 2. Deduplication
        if not self.deduplicator.should_process(track_id, normalized, confidence, current_time):
            return 
            
        # 3. Emit VEHICLE_OBSERVED Event
        event_id = str(uuid.uuid4())
        obs_event = IntelligenceEvent(
            event_id=event_id,
            event_type="VEHICLE_OBSERVED",
            camera_id=camera_id,
            stream_session_id=data.get("stream_session_id"),
            track_id=track_id,
            timestamp=dt_now,
            source="ANPR",
            payload={
                "plate": normalized,
                "confidence": confidence,
                "observation_id": obs_id
            }
        )
        await self.repo.save_event(obs_event)
        logger.info(f"[Intelligence] Emitted VEHICLE_OBSERVED for plate {normalized} on Camera {camera_id}")
        
        # 3.5 Watchlist Matching
        try:
            async with AsyncSessionLocal() as session:
                inv_repo = InvestigationRepository(session)
                matches = await inv_repo.get_active_watchlist_matches(normalized)
                if matches:
                    recent = await inv_repo.get_recent_alerts_for_plate(normalized)
                    if not recent or (dt_now - recent[0].timestamp).total_seconds() > 300:
                        for match in matches:
                            await inv_repo.create_alert(
                                rule_id="RULE-WATCHLIST-MATCH",
                                event_id=event_id,
                                severity="HIGH",
                                message=f"Watchlist match for plate {normalized}",
                                plate=normalized,
                                camera=camera_id,
                                confidence=confidence
                            )
                            logger.warning(f"[Intelligence] 🚨 WATCHLIST ALERT GENERATED: {normalized} on Camera {camera_id}")
        except Exception as e:
            logger.error(f"[Intelligence] Watchlist matching failed: {e}")
            
        # 4. Cross-Camera Correlation
        correlation_result = self.correlator.check_correlation(normalized, camera_id, current_time)
        if correlation_result:
            movement_event_id = str(uuid.uuid4())
            mov_event = IntelligenceEvent(
                event_id=movement_event_id,
                event_type="VEHICLE_MOVEMENT",
                camera_id=camera_id,
                stream_session_id=data.get("stream_session_id"),
                track_id=track_id,
                timestamp=dt_now,
                source="CORRELATOR",
                payload=correlation_result
            )
            await self.repo.save_event(mov_event)
            logger.info(f"[Intelligence] Emitted VEHICLE_MOVEMENT for plate {normalized}")

# Singleton instance
event_processor = EventProcessor()
