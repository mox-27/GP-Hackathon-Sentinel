from pydantic import BaseModel, ConfigDict
from typing import Optional, Any, Dict
from datetime import datetime

class IntelligenceEventResponse(BaseModel):
    event_id: str
    event_type: str
    camera_id: str
    stream_session_id: Optional[str] = None
    track_id: Optional[int] = None
    timestamp: datetime
    source: str
    payload: Dict[str, Any]
    schema_version: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
