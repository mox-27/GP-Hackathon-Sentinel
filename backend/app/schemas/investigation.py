from pydantic import BaseModel, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from app.schemas.event import IntelligenceEventResponse

# Watchlist Schemas
class WatchlistEntryBase(BaseModel):
    normalized_plate: str
    description: Optional[str] = None
    status: Optional[str] = "ACTIVE"

class WatchlistEntryCreate(WatchlistEntryBase):
    pass

class WatchlistEntryResponse(WatchlistEntryBase):
    id: str
    watchlist_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class WatchlistBase(BaseModel):
    name: str
    description: Optional[str] = None
    status: Optional[str] = "ACTIVE"

class WatchlistCreate(WatchlistBase):
    pass

class WatchlistUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class WatchlistResponse(WatchlistBase):
    id: str
    created_by: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    entries: List[WatchlistEntryResponse] = []
    
    model_config = ConfigDict(from_attributes=True)

# Alert Schemas
class AlertResponse(BaseModel):
    id: str
    rule_id: str
    event_id: str
    timestamp: datetime
    severity: str
    status: str
    message: str
    plate: str
    camera: str
    confidence: float
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

# Timeline and Search
class TimelineItem(BaseModel):
    timestamp: datetime
    camera: str
    location: Optional[str] = None
    event_type: str
    plate: Optional[str] = None
    confidence: Optional[float] = None
    track_id: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

class PaginatedEventResponse(BaseModel):
    items: List[IntelligenceEventResponse]
    total: int
    page: int
    size: int

class PaginatedAlertResponse(BaseModel):
    items: List[AlertResponse]
    total: int
    page: int
    size: int
