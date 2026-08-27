import asyncio
import logging
from app.services.streaming.models import Frame

logger = logging.getLogger(__name__)

class FrameQueue:
    def __init__(self, maxsize: int = 30):
        self.maxsize = maxsize
        self.queue = asyncio.Queue(maxsize=maxsize)
        self.dropped_frames = 0
        self.enqueued_frames = 0

    def put_nowait(self, frame: Frame):
        """
        Enqueues a frame. If the queue is full, implements the `drop_oldest`
        backpressure strategy to prefer real-time freshness over stale data.
        """
        if self.queue.full():
            try:
                self.queue.get_nowait()
                self.dropped_frames += 1
            except asyncio.QueueEmpty:
                pass
                
        try:
            self.queue.put_nowait(frame)
            self.enqueued_frames += 1
        except asyncio.QueueFull:
            pass # Edge case if multiple threads produce simultaneously

    async def get(self) -> Frame:
        """Wait and retrieve the next frame."""
        return await self.queue.get()

    def qsize(self) -> int:
        return self.queue.qsize()
