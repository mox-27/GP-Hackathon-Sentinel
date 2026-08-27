import pytest
import asyncio
from unittest.mock import patch, MagicMock, AsyncMock
from app.services.streaming.queue import FrameQueue
from app.services.streaming.models import Frame, TimestampSource, WorkerState, AggregateHealthState
from app.services.streaming.manager import StreamManager
import numpy as np
import time

@pytest.fixture
def mock_frame():
    return Frame(
        camera_id="test",
        stream_session_id="test_session",
        data=np.zeros((10, 10, 3), dtype=np.uint8),
        pts=None,
        timestamp=time.time(),
        timestamp_source=TimestampSource.FALLBACK_ARRIVAL_TIME,
        width=10,
        height=10,
        pixel_format="bgr24",
        frame_number=1
    )

@pytest.mark.asyncio
async def test_queue_backpressure(mock_frame):
    # Test that the queue drops the oldest frames when full
    queue = FrameQueue(maxsize=2)
    
    frame1 = mock_frame.model_copy(update={"frame_number": 1})
    frame2 = mock_frame.model_copy(update={"frame_number": 2})
    frame3 = mock_frame.model_copy(update={"frame_number": 3})
    
    queue.put_nowait(frame1)
    queue.put_nowait(frame2)
    queue.put_nowait(frame3) # Should drop frame1
    
    assert queue.qsize() == 2
    assert queue.dropped_frames == 1
    
    # Retrieve
    out1 = await queue.get()
    assert out1.frame_number == 2
    out2 = await queue.get()
    assert out2.frame_number == 3

@pytest.mark.asyncio
async def test_manager_limits_and_shutdown():
    manager = StreamManager()
    with patch("app.services.streaming.manager.settings") as mock_settings:
        mock_settings.MAX_STREAM_WORKERS = 2
        
        manager.start_camera("cam1", "rtsp://fake")
        manager.start_camera("cam2", "rtsp://fake")
        
        # This one should be rejected
        manager.start_camera("cam3", "rtsp://fake")
        
        assert len(manager.workers) == 2
        assert "cam1" in manager.workers
        assert "cam2" in manager.workers
        assert "cam3" not in manager.workers
        
        # Shutdown
        await manager.shutdown()
        assert len(manager.workers) == 0
        assert manager.state == AggregateHealthState.STOPPED
