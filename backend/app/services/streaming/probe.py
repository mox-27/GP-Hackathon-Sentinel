import asyncio
import json
import logging
from typing import Optional
from app.services.streaming.models import StreamInfo

logger = logging.getLogger(__name__)

class StreamProber:
    @staticmethod
    async def probe(rtsp_url: str, timeout: int = 60) -> Optional[StreamInfo]:
        """
        Uses ffprobe to determine actual stream properties.
        """
        safe_url = rtsp_url
        if "@" in safe_url:
            parts = safe_url.split("@")
            safe_url = f"rtsp://***:***@{parts[-1]}"
        logger.info(f"Executing ffprobe for: {safe_url}")

        cmd = [
            "ffprobe",
            "-v", "error", # Change to error to see what fails
            "-print_format", "json",
            "-show_streams",
            "-show_format",
            "-analyzeduration", "5000000",
            "-probesize", "5000000"
        ]
        
        if rtsp_url.startswith("rtsp://"):
            cmd.extend(["-rtsp_transport", "tcp"])
            
        cmd.append(rtsp_url)

        try:
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )

            stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=timeout)

            if process.returncode != 0:
                logger.error(f"ffprobe failed with code {process.returncode}: {stderr.decode()}")
                return None

            data = json.loads(stdout.decode())
            streams = data.get("streams", [])
            
            # Find the first video stream
            video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
            
            if not video_stream:
                logger.error("No video stream found in probe data.")
                return None

            # Calculate FPS from avg_frame_rate (e.g., "25/1")
            fps = 0.0
            avg_frame_rate = video_stream.get("avg_frame_rate", "0/0")
            if "/" in avg_frame_rate:
                num, den = avg_frame_rate.split("/")
                if float(den) > 0:
                    fps = float(num) / float(den)
            
            format_info = data.get("format", {})
            bitrate = format_info.get("bit_rate")
            bitrate_kbps = int(bitrate) // 1000 if bitrate else None

            return StreamInfo(
                codec=video_stream.get("codec_name", "unknown"),
                width=video_stream.get("width", 0),
                height=video_stream.get("height", 0),
                fps=fps,
                time_base=video_stream.get("time_base", "1/90000"),
                video_stream_index=video_stream.get("index", 0),
                bitrate_kbps=bitrate_kbps
            )

        except asyncio.TimeoutError:
            logger.error("ffprobe timed out")
            # Ensure process is killed on timeout
            try:
                process.kill()
            except ProcessLookupError:
                pass
            return None
        except Exception as e:
            logger.error(f"Error during stream probe: {e}")
            return None
