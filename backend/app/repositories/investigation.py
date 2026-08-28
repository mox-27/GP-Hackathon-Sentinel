import uuid
from typing import List, Optional, Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc, asc
from app.models.investigation import Watchlist, WatchlistEntry, Alert, AuditLog
from app.models.event import IntelligenceEvent, VehicleObservation

class InvestigationRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
        
    async def log_audit(self, user_id: str, action: str, target_type: str, target_id: str, details: Optional[str] = None):
        log = AuditLog(
            id=str(uuid.uuid4()),
            user_id=user_id,
            action=action,
            target_type=target_type,
            target_id=target_id,
            details=details
        )
        self.session.add(log)
        await self.session.commit()

    # --- WATCHLISTS ---
    async def get_watchlists(self) -> List[Watchlist]:
        result = await self.session.execute(select(Watchlist))
        return list(result.scalars().all())
        
    async def create_watchlist(self, name: str, description: Optional[str], status: str, created_by: str) -> Watchlist:
        wl = Watchlist(id=str(uuid.uuid4()), name=name, description=description, status=status, created_by=created_by)
        self.session.add(wl)
        await self.session.commit()
        await self.session.refresh(wl)
        return wl
        
    async def get_watchlist(self, watchlist_id: str) -> Optional[Watchlist]:
        result = await self.session.execute(select(Watchlist).where(Watchlist.id == watchlist_id))
        return result.scalars().first()
        
    # --- WATCHLIST ENTRIES ---
    async def add_watchlist_entry(self, watchlist_id: str, plate: str, description: Optional[str], status: str) -> WatchlistEntry:
        entry = WatchlistEntry(
            id=str(uuid.uuid4()),
            watchlist_id=watchlist_id,
            normalized_plate=plate,
            description=description,
            status=status
        )
        self.session.add(entry)
        await self.session.commit()
        await self.session.refresh(entry)
        return entry
        
    async def get_active_watchlist_matches(self, plate: str) -> List[WatchlistEntry]:
        stmt = select(WatchlistEntry).where(
            WatchlistEntry.normalized_plate == plate,
            WatchlistEntry.status == "ACTIVE"
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    # --- ALERTS ---
    async def create_alert(self, rule_id: str, event_id: str, severity: str, message: str, plate: str, camera: str, confidence: float) -> Alert:
        from datetime import datetime, timezone
        alert = Alert(
            id=str(uuid.uuid4()),
            rule_id=rule_id,
            event_id=event_id,
            timestamp=datetime.now(timezone.utc),
            severity=severity,
            message=message,
            plate=plate,
            camera=camera,
            confidence=confidence
        )
        self.session.add(alert)
        await self.session.commit()
        await self.session.refresh(alert)
        return alert
        
    async def get_alert(self, alert_id: str) -> Optional[Alert]:
        result = await self.session.execute(select(Alert).where(Alert.id == alert_id))
        return result.scalars().first()
        
    async def update_alert_status(self, alert: Alert, status: str) -> Alert:
        alert.status = status
        await self.session.commit()
        await self.session.refresh(alert)
        return alert
        
    async def get_recent_alerts_for_plate(self, plate: str, minutes: int = 5) -> List[Alert]:
        stmt = select(Alert).where(
            Alert.plate == plate,
        ).order_by(desc(Alert.timestamp)).limit(1) # simplifying deduplication check
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def search_alerts(self, page: int = 1, size: int = 50) -> Tuple[List[Alert], int]:
        stmt = select(Alert)
        count_stmt = select(func.count()).select_from(Alert)
        total = await self.session.scalar(count_stmt)
        stmt = stmt.order_by(desc(Alert.created_at)).offset((page-1)*size).limit(size)
        result = await self.session.execute(stmt)
        return list(result.scalars().all()), total

    # --- SEARCH & TIMELINE ---
    async def search_events(self, plate: Optional[str] = None, camera: Optional[str] = None, event_type: Optional[str] = None, start_time=None, end_time=None, page: int = 1, size: int = 50) -> Tuple[List[IntelligenceEvent], int]:
        stmt = select(IntelligenceEvent)
        if plate:
            stmt = stmt.where(IntelligenceEvent.payload["plate"].as_string() == plate)
        if camera:
            stmt = stmt.where(IntelligenceEvent.camera_id == camera)
        if event_type:
            stmt = stmt.where(IntelligenceEvent.event_type == event_type)
        if start_time:
            stmt = stmt.where(IntelligenceEvent.timestamp >= start_time)
        if end_time:
            stmt = stmt.where(IntelligenceEvent.timestamp <= end_time)
            
        count_stmt = select(func.count()).select_from(stmt.subquery())
        total = await self.session.scalar(count_stmt)
        
        stmt = stmt.order_by(desc(IntelligenceEvent.timestamp)).offset((page-1)*size).limit(size)
        result = await self.session.execute(stmt)
        return list(result.scalars().all()), total

    async def get_vehicle_timeline(self, plate: str, start_time=None, end_time=None) -> List[IntelligenceEvent]:
        # Based on events associated with the plate
        stmt = select(IntelligenceEvent).where(
            IntelligenceEvent.payload["plate"].as_string() == plate
        )
        if start_time:
            stmt = stmt.where(IntelligenceEvent.timestamp >= start_time)
        if end_time:
            stmt = stmt.where(IntelligenceEvent.timestamp <= end_time)
            
        stmt = stmt.order_by(asc(IntelligenceEvent.timestamp))
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
