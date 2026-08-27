import asyncio
import time
import logging
from typing import Optional
from app.services.streaming.queue import FrameQueue
from app.services.ai.detector import YOLODetector
from app.services.ai.models import AIResult
from app.core.config import settings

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
                active = len([t for t in tracks if t.state == 'ACTIVE'])
                logger.info(f"AI [{self.camera_id}] processed frame {frame.frame_number}. Detections: {len(detections)}. Active tracks: {active}")
                    
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"AI loop error for {self.camera_id}: {e}")
                await asyncio.sleep(1) # Prevent hot loop on error
