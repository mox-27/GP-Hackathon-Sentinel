import asyncio
import logging
from typing import Dict, Optional
from app.services.streaming.worker import CameraWorker
from app.services.streaming.models import AggregateHealthState, WorkerState
from app.services.ai.processor import AIProcessor
from app.core.config import settings

logger = logging.getLogger(__name__)

class StreamManager:
    def __init__(self):
        self.workers: Dict[str, CameraWorker] = {}
        self.processors: Dict[str, AIProcessor] = {}
        self.state = AggregateHealthState.STOPPED
        self._shutdown_event = asyncio.Event()

    def start_camera(self, camera_id: str, rtsp_url: str):
        if self._shutdown_event.is_set():
            logger.warning("StreamManager is shutting down, cannot start new cameras.")
            return

        if camera_id in self.workers:
            logger.info(f"Camera {camera_id} is already managed.")
            return
            
        if len(self.workers) >= settings.MAX_STREAM_WORKERS:
            logger.warning(f"Cannot start camera {camera_id}, MAX_STREAM_WORKERS ({settings.MAX_STREAM_WORKERS}) reached.")
            return

        worker = CameraWorker(camera_id, rtsp_url)
        self.workers[camera_id] = worker
        self.state = self._evaluate_health()
        
        processor = AIProcessor(camera_id, worker)
        self.processors[camera_id] = processor
        
        worker.start()
        processor.start()

    async def stop_camera(self, camera_id: str):
        if camera_id in self.processors:
            await self.processors[camera_id].stop()
            del self.processors[camera_id]
            
        if camera_id in self.workers:
            worker = self.workers[camera_id]
            await worker.stop()
            del self.workers[camera_id]
            self.state = self._evaluate_health()

    async def shutdown(self):
        logger.info("Initiating StreamManager graceful shutdown...")
        self._shutdown_event.set()
        self.state = AggregateHealthState.STOPPING
        
        processor_stop_tasks = [p.stop() for p in self.processors.values()]
        if processor_stop_tasks:
            await asyncio.wait(processor_stop_tasks, timeout=5.0)
            
        stop_tasks = [worker.stop() for worker in self.workers.values()]
        if stop_tasks:
            # Wait for all workers to shut down cooperatively with a hard timeout of 10 seconds
            done, pending = await asyncio.wait(stop_tasks, timeout=10.0)
            if pending:
                logger.error(f"{len(pending)} workers failed to shut down within timeout.")
                
        self.processors.clear()
        self.workers.clear()
        self.state = AggregateHealthState.STOPPED
        logger.info("StreamManager shutdown complete.")

    def _evaluate_health(self) -> AggregateHealthState:
        if self._shutdown_event.is_set():
            return AggregateHealthState.STOPPING
            
        if not self.workers:
            return AggregateHealthState.STOPPED
            
        states = [w.state for w in self.workers.values()]
        
        if all(s == WorkerState.RUNNING for s in states):
            return AggregateHealthState.ALL_HEALTHY
            
        if all(s in (WorkerState.FAILED, WorkerState.STOPPED) for s in states):
            return AggregateHealthState.ALL_FAILED
            
        return AggregateHealthState.DEGRADED

    def get_aggregate_status(self) -> dict:
        self.state = self._evaluate_health()
        return {
            "status": self.state.value,
            "active_workers": len(self.workers),
            "max_workers": settings.MAX_STREAM_WORKERS,
            "cameras": [w.get_health() for w in self.workers.values()]
        }

    def get_camera_health(self, camera_id: str) -> dict:
        worker = self.workers.get(camera_id)
        if not worker:
            return {"status": "not_managed"}
        return worker.get_health()

    def get_worker(self, camera_id: str) -> Optional[CameraWorker]:
        return self.workers.get(camera_id)

# Global singleton
stream_manager = StreamManager()
