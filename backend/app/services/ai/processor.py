import asyncio
import time
import logging
from typing import Optional
from app.services.streaming.queue import FrameQueue
from app.services.ai.detector import YOLODetector
from app.services.ai.models import AIResult
from app.services.ai.anpr.detector import YOLOPlateDetector
from app.services.ai.anpr.preprocessor import PlatePreprocessor
from app.services.ai.anpr.ocr import EasyOCREngine
from app.services.ai.anpr.normalizer import PlateNormalizer
from app.services.ai.anpr.models import ANPRObservation
from app.services.intelligence.processor import event_processor
from app.core.config import settings
import uuid

logger = logging.getLogger("uvicorn.error")

class AIProcessor:
    """
    Consumes frames from a CameraWorker's FrameQueue, applies FPS sampling,
    and executes AI inference using an isolated detector.
    """
    def __init__(self, camera_id: str, queue: FrameQueue):
        self.camera_id = camera_id
        self.queue = queue
        self.detector = YOLODetector()
        
        # ANPR Pipeline
        self.plate_detector = YOLOPlateDetector()
        self.preprocessor = PlatePreprocessor()
        self.ocr_engine = EasyOCREngine()
        self.normalizer = PlateNormalizer()
        
        self.target_fps = settings.AI_INFERENCE_FPS
        self.frame_interval = 1.0 / self.target_fps if self.target_fps > 0 else 0
        self.running = False
        self._task: Optional[asyncio.Task] = None
        
        # Metrics
        self.frames_processed = 0
        self.frames_skipped = 0
        self.last_inference_time = 0.0

    def start(self):
        if not self.running:
            self.running = True
            self._task = asyncio.create_task(self._process_loop())
            logger.info(f"Started AIProcessor for camera {self.camera_id} at {self.target_fps} FPS")

    async def stop(self):
        self.running = False
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
            logger.info(f"Stopped AIProcessor for camera {self.camera_id}")

    async def _process_loop(self):
        # Initial load to avoid stalling on first frame
        try:
            # We must load it in thread since it's blocking
            await asyncio.to_thread(self.detector.load)
            await asyncio.to_thread(self.plate_detector.load)
            await asyncio.to_thread(self.ocr_engine.load)
        except Exception as e:
            logger.error(f"AI load failed for {self.camera_id}: {e}")
            # If load fails, we still loop to consume queue and avoid memory leaks
            
        while self.running:
            try:
                # Wait for next frame
                frame = await self.queue.get()
                current_time = time.time()
                
                # Check sampling rate
                if current_time - self.last_inference_time < self.frame_interval:
                    self.frames_skipped += 1
                    continue
                    
                self.last_inference_time = current_time
                
                # Offload inference to thread to unblock asyncio loop
                detections, tracks = await asyncio.to_thread(self.detector.infer, frame)
                self.frames_processed += 1
                
                result = AIResult(
                    camera_id=frame.camera_id,
                    stream_session_id=frame.stream_session_id,
                    frame_timestamp=frame.timestamp,
                    pts=frame.pts,
                    frame_number=frame.frame_number,
                    tracks=tracks,
                    detections=detections
                )
                
                # TODO: Dispatch AIResult to downstream Event bus or ANPR phase
                active_tracks = [t for t in tracks if t.state == 'ACTIVE']
                logger.info(f"AI [{self.camera_id}] processed frame {frame.frame_number}. Detections: {len(detections)}. Active tracks: {len(active_tracks)}")
                
                # --- ANPR Pipeline ---
                for track in active_tracks:
                    bbox = track.current_bbox
                    
                    x1 = max(0, bbox.x1)
                    y1 = max(0, bbox.y1)
                    x2 = min(frame.data.shape[1], bbox.x2)
                    y2 = min(frame.data.shape[0], bbox.y2)
                    
                    if x2 <= x1 or y2 <= y1:
                        continue
                        
                    vehicle_crop = frame.data[y1:y2, x1:x2]
                    
                    plate_bbox, plate_conf = await asyncio.to_thread(self.plate_detector.detect, vehicle_crop)
                    # DEBUG LOG
                    logger.info(f"ANPR [{self.camera_id}] Track {track.track_id} - Plate Detect Conf: {plate_conf}")
                    
                    if plate_bbox and plate_conf >= 0.1:
                        px1 = max(0, plate_bbox.x1)
                        py1 = max(0, plate_bbox.y1)
                        px2 = min(vehicle_crop.shape[1], plate_bbox.x2)
                        py2 = min(vehicle_crop.shape[0], plate_bbox.y2)
                        
                        plate_crop = vehicle_crop[py1:py2, px1:px2]
                        processed = self.preprocessor.process(plate_crop)
                        
                        raw_text, ocr_conf = await asyncio.to_thread(self.ocr_engine.recognize, processed)
                        # DEBUG LOG
                        logger.info(f"ANPR [{self.camera_id}] Track {track.track_id} - Raw OCR: '{raw_text}' (Conf: {ocr_conf:.2f})")
                        
                        norm_text, validation = self.normalizer.normalize(raw_text)
                        
                        # We will log the ANPRObservation even if validation is INVALID for debugging
                        obs = ANPRObservation(
                            observation_id=str(uuid.uuid4()),
                            camera_id=self.camera_id,
                            stream_session_id=frame.stream_session_id,
                            track_id=track.track_id,
                            timestamp=frame.timestamp,
                            raw_plate_text=raw_text,
                            normalized_plate_text=norm_text,
                            plate_validation=validation,
                            plate_detection_confidence=plate_conf,
                            ocr_confidence=ocr_conf,
                            association_confidence=1.0,
                            plate_bounding_box=plate_bbox,
                            model_version="easyocr-v1"
                        )
                        logger.info(f"ANPR [{self.camera_id}] Track {track.track_id}: {norm_text} ({validation.value}) OCR:{ocr_conf:.2f} Plate:{plate_conf:.2f}")
                        
                        if validation.value != "INVALID":
                            await event_processor.dispatch({
                                "track_id": track.track_id,
                                "plate_text": norm_text,
                                "plate_confidence": plate_conf,
                                "camera_id": self.camera_id,
                                "stream_session_id": frame.stream_session_id,
                                "class_name": track.label if hasattr(track, "label") else "vehicle",
                                "detection_confidence": getattr(track, "confidence", 0.0),
                                "plate_detection_confidence": plate_conf
                            })
                    
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"AI loop error for {self.camera_id}: {e}")
                await asyncio.sleep(1) # Prevent hot loop on error
