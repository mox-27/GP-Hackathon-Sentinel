from pydantic import BaseModel
from enum import Enum
from app.services.ai.models import BoundingBox

class PlateValidation(str, Enum):
    VALID = "VALID"
    POSSIBLY_VALID = "POSSIBLY_VALID"
    INVALID = "INVALID"
    UNKNOWN = "UNKNOWN"

class ANPRObservation(BaseModel):
    observation_id: str
    camera_id: str
    stream_session_id: str
    track_id: str
    timestamp: float
    raw_plate_text: str
    normalized_plate_text: str
    plate_validation: PlateValidation
    plate_detection_confidence: float
    ocr_confidence: float
    association_confidence: float
    plate_bounding_box: BoundingBox
    model_version: str
