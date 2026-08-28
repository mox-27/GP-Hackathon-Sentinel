import asyncio
import logging
from typing import Optional, AsyncGenerator
import numpy as np

logger = logging.getLogger(__name__)

class FFmpegRTSPClient:
    def __init__(self, rtsp_url: str, width: int, height: int, pix_fmt: str = "bgr24"):
        self.rtsp_url = rtsp_url
        self.width = width
        self.height = height
        self.pix_fmt = pix_fmt
        
        # 3 channels for bgr24/rgb24
        self.frame_size = width * height * 3
        self.process: Optional[asyncio.subprocess.Process] = None
        self._stderr_task: Optional[asyncio.Task] = None

    def _build_command(self) -> list:
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
        
        # If it's a static demo file, loop it and read at native framerate
        if self.rtsp_url.endswith('.mp4'):
            cmd.extend(["-re", "-stream_loop", "-1"])
            
        if self.rtsp_url.startswith("rtsp://"):
            cmd.extend(["-rtsp_transport", "tcp"])
            
        cmd.extend([
            "-i", self.rtsp_url,
            "-f", "rawvideo",
            "-pix_fmt", self.pix_fmt,
            "-s", f"{self.width}x{self.height}",
            "pipe:1"
        ])
        return cmd

    async def start(self):
        cmd = self._build_command()
        
        # Hide sensitive URLs in logs
        safe_url = self.rtsp_url
        if "@" in safe_url:
            parts = safe_url.split("@")
            safe_url = f"rtsp://***:***@{parts[-1]}"
            
        logger.info(f"Starting FFmpeg for RTSP stream: {safe_url}")
        
        self.process = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        # Start a background task to consume stderr so it doesn't block the pipe buffer
        self._stderr_task = asyncio.create_task(self._consume_stderr())

    async def _consume_stderr(self):
        if not self.process or not self.process.stderr:
            return
            
        while True:
            line = await self.process.stderr.readline()
            if not line:
                break
            # Uncomment to debug FFmpeg internals
            # logger.debug(f"ffmpeg: {line.decode().strip()}")

    async def read_frames(self) -> AsyncGenerator[np.ndarray, None]:
        if not self.process or not self.process.stdout:
            raise RuntimeError("Process not started")
            
        while True:
            try:
                # Read exactly one frame of raw bytes
                raw_frame = await self.process.stdout.readexactly(self.frame_size)
                
                # Convert to numpy array
                frame_array = np.frombuffer(raw_frame, dtype=np.uint8)
                frame_array = frame_array.reshape((self.height, self.width, 3))
                
                yield frame_array
            except asyncio.IncompleteReadError:
                logger.warning("FFmpeg stream ended or incomplete read")
                break
            except Exception as e:
                logger.error(f"Error reading frame from FFmpeg: {e}")
                break

    async def stop(self):
        if self.process:
            try:
                self.process.kill()
            except ProcessLookupError:
                pass
            await self.process.wait()
            self.process = None
            
        if self._stderr_task:
            self._stderr_task.cancel()
            try:
                await self._stderr_task
            except asyncio.CancelledError:
                pass
