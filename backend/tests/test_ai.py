import pytest
import asyncio
import time
import numpy as np
from unittest.mock import patch
from app.services.streaming.queue import FrameQueue
from app.services.streaming.models import Frame, TimestampSource
from app.services.ai.processor import AIProcessor
from app.services.ai.models import TrackState, BoundingBox

@pytest.fixture
def mock_frame():
    return Frame(
        camera_id="test",
        stream_session_id="session1",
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
async def test_ai_processor_sampling(mock_frame):
    queue = FrameQueue(maxsize=10)
    processor = AIProcessor("test", queue)
    processor.target_fps = 5
    processor.frame_interval = 0.2
    
    with patch("app.services.ai.processor.YOLODetector.infer") as mock_infer, \
         patch("app.services.ai.processor.YOLODetector.load") as mock_load:
         
        mock_infer.return_value = ([], [])
        
        processor.start()
        await asyncio.sleep(0.1)
        
        for i in range(5):
            f = mock_frame.model_copy(update={"frame_number": i, "timestamp": time.time()})
            queue.put_nowait(f)
            
        await asyncio.sleep(0.3)
        
        assert processor.frames_skipped > 0
        await processor.stop()

def test_track_manager():
    from app.services.ai.detector import TrackManager
    
    manager = TrackManager(max_lost_seconds=1.0)
    
    class FakeFrame:
        camera_id = "test"
        stream_session_id = "test"
        timestamp = 1.0
        
    frame1 = FakeFrame()
    bbox = BoundingBox(x1=0, y1=0, x2=10, y2=10)
    
    tracks = manager.update(frame1, [{"track_id": "1", "class_name": "car", "bbox": bbox, "conf": 0.9}])
    assert len(tracks) == 1
    assert tracks[0].state == TrackState.NEW
    
    frame2 = FakeFrame()
    frame2.timestamp = 1.5
    tracks = manager.update(frame2, [{"track_id": "1", "class_name": "car", "bbox": bbox, "conf": 0.9}])
    assert len(tracks) == 1
    assert tracks[0].state == TrackState.ACTIVE
    
    frame3 = FakeFrame()
    frame3.timestamp = 2.0
    tracks = manager.update(frame3, [])
    assert len(tracks) == 1
    assert tracks[0].state == TrackState.LOST
    
    frame4 = FakeFrame()
    frame4.timestamp = 3.5
    tracks = manager.update(frame4, [])
    assert len(tracks) == 1
    assert tracks[0].state == TrackState.ENDED
