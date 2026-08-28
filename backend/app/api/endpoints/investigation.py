from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime
from app.core.database import get_db
from app.api.deps import require_role
from app.repositories.investigation import InvestigationRepository
from app.schemas.investigation import PaginatedEventResponse, TimelineItem

router = APIRouter()

@router.get("/events", response_model=PaginatedEventResponse)
async def search_events(
    plate: Optional[str] = None,
    camera: Optional[str] = None,
    event_type: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))
):
    repo = InvestigationRepository(db)
    events, total = await repo.search_events(plate, camera, event_type, start_time, end_time, page, size)
    
    # Audit log if searching by plate (privacy requirement)
    if plate:
        await repo.log_audit(user["user_id"], "SEARCH_PLATE", "EVENT", plate, f"Searched for plate {plate}")
        
    return PaginatedEventResponse(items=events, total=total, page=page, size=size)

@router.get("/vehicles/{plate}/timeline", response_model=list[TimelineItem])
async def get_vehicle_timeline(
    plate: str,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))
):
    repo = InvestigationRepository(db)
    events = await repo.get_vehicle_timeline(plate, start_time, end_time)
    
    await repo.log_audit(user["user_id"], "VIEW_TIMELINE", "VEHICLE", plate, f"Viewed timeline for {plate}")
    
    timeline = []
    for evt in events:
        payload = evt.payload
        timeline.append(TimelineItem(
            timestamp=evt.timestamp,
            camera=evt.camera_id,
            location=None, # TBD from camera metadata if we had it
            event_type=evt.event_type,
            plate=payload.get("normalized_plate"),
            confidence=payload.get("confidence"),
            track_id=evt.track_id
        ))
    return timeline
