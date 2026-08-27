from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from datetime import datetime
from app.core.database import get_db
from app.models.event import IntelligenceEvent
from app.schemas.event import IntelligenceEventResponse

router = APIRouter(prefix="/events", tags=["events"])

@router.get("", response_model=List[IntelligenceEventResponse])
async def get_events(
    event_type: Optional[str] = None,
    camera_id: Optional[str] = None,
    plate: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    query = select(IntelligenceEvent).order_by(IntelligenceEvent.timestamp.desc())
    
    if event_type:
        query = query.where(IntelligenceEvent.event_type == event_type)
    if camera_id:
        query = query.where(IntelligenceEvent.camera_id == camera_id)
    if start_time:
        query = query.where(IntelligenceEvent.timestamp >= start_time)
    if end_time:
        query = query.where(IntelligenceEvent.timestamp <= end_time)
        
    result = await db.execute(query.limit(limit))
    events = result.scalars().all()
    
    # Filter by plate in JSON payload
    if plate:
        plate = plate.upper()
        # Fallback to python filtering for JSONB payload since it's a hackathon
        events = [e for e in events if e.payload.get("plate") == plate]
        
    return events
