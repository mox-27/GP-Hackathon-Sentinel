import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from app.services.streaming.probe import StreamProber
from app.services.streaming.ffmpeg_client import FFmpegRTSPClient
import json

@pytest.mark.asyncio
@patch("asyncio.create_subprocess_exec")
async def test_stream_prober_success(mock_exec):
    mock_process = AsyncMock()
    mock_process.returncode = 0
    
    mock_stdout = json.dumps({
        "streams": [
            {
                "codec_type": "video",
                "codec_name": "h264",
                "width": 1920,
                "height": 1080,
                "avg_frame_rate": "25/1",
                "time_base": "1/90000",
                "index": 0
            }
        ],
        "format": {
            "bit_rate": "1000000"
        }
    }).encode()
    
    mock_process.communicate.return_value = (mock_stdout, b"")
    mock_exec.return_value = mock_process
    
    info = await StreamProber.probe("rtsp://test")
    
    assert info is not None
    assert info.codec == "h264"
    assert info.width == 1920
    assert info.fps == 25.0
    assert info.bitrate_kbps == 1000

@pytest.mark.asyncio
@patch("asyncio.create_subprocess_exec")
async def test_ffmpeg_client_reads_frames(mock_exec):
    mock_process = AsyncMock()
    mock_stdout = AsyncMock()
    
    # 10x10 frame in bgr24 = 300 bytes
    frame_bytes = b"\x00" * 300
    mock_stdout.readexactly.side_effect = [frame_bytes, asyncio.IncompleteReadError(b"", 300)]
    
    mock_process.stdout = mock_stdout
    mock_process.stderr = AsyncMock()
    mock_process.stderr.readline.return_value = b""
    mock_exec.return_value = mock_process
    
    client = FFmpegRTSPClient("rtsp://test", 10, 10, "bgr24")
    await client.start()
    
    frames = []
    async for frame in client.read_frames():
        frames.append(frame)
        
    assert len(frames) == 1
    assert frames[0].shape == (10, 10, 3)
    
    await client.stop()
