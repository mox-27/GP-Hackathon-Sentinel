from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import require_role
from app.repositories.investigation import InvestigationRepository
from app.schemas.investigation import PaginatedAlertResponse, AlertResponse

router = APIRouter()

@router.get("/", response_model=PaginatedAlertResponse)
async def list_alerts(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))
):
    repo = InvestigationRepository(db)
    alerts, total = await repo.search_alerts(page, size)
    return PaginatedAlertResponse(items=alerts, total=total, page=page, size=size)

@router.post("/{alert_id}/acknowledge", response_model=AlertResponse)
async def acknowledge_alert(
    alert_id: str,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR"]))
):
    repo = InvestigationRepository(db)
    alert = await repo.get_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
        
    prev_status = alert.status
    alert = await repo.update_alert_status(alert, "ACKNOWLEDGED")
    await repo.log_audit(user["user_id"], "ACKNOWLEDGE_ALERT", "ALERT", alert.id, f"{prev_status} -> ACKNOWLEDGED")
    return alert

@router.post("/{alert_id}/resolve", response_model=AlertResponse)
async def resolve_alert(
    alert_id: str,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR"]))
):
    repo = InvestigationRepository(db)
    alert = await repo.get_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
        
    prev_status = alert.status
    alert = await repo.update_alert_status(alert, "RESOLVED")
    await repo.log_audit(user["user_id"], "RESOLVE_ALERT", "ALERT", alert.id, f"{prev_status} -> RESOLVED")
    return alert
