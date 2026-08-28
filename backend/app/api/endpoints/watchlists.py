from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_db
from app.api.deps import require_role
from app.repositories.investigation import InvestigationRepository
from app.schemas.investigation import WatchlistResponse, WatchlistCreate, WatchlistEntryCreate, WatchlistEntryResponse

router = APIRouter()

@router.get("/", response_model=List[WatchlistResponse])
async def list_watchlists(
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))
):
    repo = InvestigationRepository(db)
    return await repo.get_watchlists()

@router.post("/", response_model=WatchlistResponse)
async def create_watchlist(
    data: WatchlistCreate,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR"]))
):
    repo = InvestigationRepository(db)
    wl = await repo.create_watchlist(data.name, data.description, data.status, user["user_id"])
    await repo.log_audit(user["user_id"], "CREATE_WATCHLIST", "WATCHLIST", wl.id, data.name)
    return wl

@router.post("/{watchlist_id}/entries", response_model=WatchlistEntryResponse)
async def add_entry(
    watchlist_id: str,
    data: WatchlistEntryCreate,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR"]))
):
    repo = InvestigationRepository(db)
    wl = await repo.get_watchlist(watchlist_id)
    if not wl:
        raise HTTPException(status_code=404, detail="Watchlist not found")
        
    entry = await repo.add_watchlist_entry(watchlist_id, data.normalized_plate, data.description, data.status)
    await repo.log_audit(user["user_id"], "ADD_WATCHLIST_ENTRY", "WATCHLIST_ENTRY", entry.id, data.normalized_plate)
    return entry
