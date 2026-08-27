from pydantic import BaseModel
from typing import Optional, List
from enum import Enum
from app.services.streaming.models import TimestampSource

class BoundingBox(BaseModel):
    x1: int
    y1: int
    x2: int
    y2: int

class Detection(BaseModel):
    detection_id: str
    camera_id: str
    stream_session_id: str
    timestamp: float
    pts: Optional[int]
    timestamp_source: TimestampSource
    frame_number: int
    class_id: int
    class_name: str
    confidence: float
    bounding_box: BoundingBox

class TrackState(str, Enum):
    NEW = "NEW"
    ACTIVE = "ACTIVE"
    LOST = "LOST"
    ENDED = "ENDED"

class Track(BaseModel):
    track_id: str
    camera_id: str
    stream_session_id: str
    class_name: str
    current_bbox: BoundingBox
    confidence: float
    first_seen: float
    last_seen: float
    frame_count: int
    state: TrackState

class AIResult(BaseModel):
    camera_id: str
    stream_session_id: str
    frame_timestamp: float
    pts: Optional[int]
    frame_number: int
    tracks: List[Track]
    detections: List[Detection]
