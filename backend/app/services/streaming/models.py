from pydantic import BaseModel, ConfigDict
from typing import Optional, Any
from enum import Enum
import numpy as np

class WorkerState(str, Enum):
    CREATED = "CREATED"
    STARTING = "STARTING"
    CONNECTING = "CONNECTING"
    RUNNING = "RUNNING"
    RECONNECTING = "RECONNECTING"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

class AggregateHealthState(str, Enum):
    ALL_HEALTHY = "ALL_HEALTHY"
    DEGRADED = "DEGRADED"
    ALL_FAILED = "ALL_FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

class TimestampSource(str, Enum):
    STREAM_PTS = "STREAM_PTS"
    STREAM_TIMESTAMP = "STREAM_TIMESTAMP"
    FALLBACK_ARRIVAL_TIME = "FALLBACK_ARRIVAL_TIME"

class Frame(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    camera_id: str
    stream_session_id: str
    data: np.ndarray # The raw frame pixels
    pts: Optional[int]
    timestamp: Optional[float] # In seconds
    timestamp_source: TimestampSource
    width: int
    height: int
    pixel_format: str
    frame_number: int

class StreamInfo(BaseModel):
    codec: str
    width: int
    height: int
    fps: float
    time_base: str
    video_stream_index: int
    bitrate_kbps: Optional[int] = None
