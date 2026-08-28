import asyncio
import logging
import time
import uuid
from typing import Optional
from app.services.streaming.models import WorkerState, TimestampSource, Frame, StreamInfo
from app.services.streaming.probe import StreamProber
from app.services.streaming.ffmpeg_client import FFmpegRTSPClient
from app.services.streaming.queue import FrameQueue
from app.core.config import settings

logger = logging.getLogger(__name__)

class CameraWorker:
    def __init__(self, camera_id: str, rtsp_url: str):
        self.camera_id = camera_id
        self.rtsp_url = rtsp_url
        self.worker_id = str(uuid.uuid4())
        self.stream_session_id: Optional[str] = None
        self.state = WorkerState.CREATED
        self.stream_info: Optional[StreamInfo] = None
        
        self.reconnect_count = 0
        self.last_frame_time: Optional[float] = None
        self.queue = FrameQueue(maxsize=settings.STREAM_QUEUE_SIZE)
        
        self.latest_frame: Optional[Frame] = None
        self.new_frame_cond = asyncio.Condition()
        
        self.latest_annotated_frame: Optional[Frame] = None
        self.new_annotated_frame_cond = asyncio.Condition()
        
        self._task: Optional[asyncio.Task] = None
        self._stop_event = asyncio.Event()

    def start(self):
        if self.state in (WorkerState.CREATED, WorkerState.STOPPED):
            self._stop_event.clear()
            self.state = WorkerState.STARTING
            self._task = asyncio.create_task(self._run_loop())

    async def stop(self):
        self.state = WorkerState.STOPPING
        self._stop_event.set()
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
            except Exception as e:
                logger.error(f"Worker {self.camera_id} stopped with error: {e}")
        self.state = WorkerState.STOPPED

    async def _run_loop(self):
        while not self._stop_event.is_set():
            client = None
            try:
                self.state = WorkerState.CONNECTING
                self.stream_session_id = str(uuid.uuid4())
                
                working_url = self.rtsp_url
                # Workaround: HLS fallback for unreachable RTSP port
                if working_url.startswith("rtsp://live.corp8.cloud:8554/"):
                    working_url = working_url.replace("rtsp://live.corp8.cloud:8554/", "https://live.corp8.cloud/live/") + "/index.m3u8"
                
                # Probe stream properties
                logger.info(f"Probing stream for camera {self.camera_id} (Worker {self.worker_id})...")
                self.stream_info = await StreamProber.probe(working_url)
                
                if not self.stream_info:
                    raise Exception("Failed to probe stream properties")
                    
                if self.stream_info.width == 0 or self.stream_info.height == 0:
                    raise Exception(f"Invalid stream dimensions: {self.stream_info.width}x{self.stream_info.height}")
                
                # Start FFmpeg decoding
                client = FFmpegRTSPClient(
                    rtsp_url=working_url,
                    width=self.stream_info.width,
                    height=self.stream_info.height,
                    pix_fmt="bgr24"
                )
                
                await client.start()
                self.state = WorkerState.RUNNING
                self.reconnect_count = 0
                logger.info(f"Camera {self.camera_id} running (Session: {self.stream_session_id})")
                
                frame_number = 0
                
                async for raw_frame in client.read_frames():
                    if self._stop_event.is_set():
                        break
                        
                    self.last_frame_time = time.time()
                    
                    frame = Frame(
                        camera_id=self.camera_id,
                        stream_session_id=self.stream_session_id,
                        data=raw_frame,
                        pts=None,
                        timestamp=time.time(),
                        timestamp_source=TimestampSource.FALLBACK_ARRIVAL_TIME,
                        width=self.stream_info.width,
                        height=self.stream_info.height,
                        pixel_format="bgr24",
                        frame_number=frame_number
                    )
                    
                    self.queue.put_nowait(frame)
                    self.latest_frame = frame
                    async with self.new_frame_cond:
                        self.new_frame_cond.notify_all()
                    frame_number += 1
                
                if client:
                    await client.stop()
                
                if not self._stop_event.is_set():
                    raise Exception("Stream ended unexpectedly")
                    
            except Exception as e:
                logger.error(f"Stream error for camera {self.camera_id}: {e}")
                
                if client:
                    await client.stop()
                
                if self._stop_event.is_set():
                    break
                    
                # Backoff and reconnect
                self.reconnect_count += 1
                self.state = WorkerState.RECONNECTING
                
                backoff_time = min(2 ** self.reconnect_count, 60) # max 60s
                logger.info(f"Camera {self.camera_id} waiting {backoff_time}s before reconnect...")
                await asyncio.sleep(backoff_time)
                
    def get_health(self) -> dict:
        return {
            "camera_id": self.camera_id,
            "worker_id": self.worker_id,
            "state": self.state.value,
            "last_frame_time": self.last_frame_time,
            "runtime_codec": self.stream_info.codec if self.stream_info else None,
            "width": self.stream_info.width if self.stream_info else None,
            "height": self.stream_info.height if self.stream_info else None,
            "fps": self.stream_info.fps if self.stream_info else None,
            "reconnects": self.reconnect_count,
            "session_id": self.stream_session_id,
            "queue_depth": self.queue.qsize(),
            "dropped_frames": self.queue.dropped_frames
        }
