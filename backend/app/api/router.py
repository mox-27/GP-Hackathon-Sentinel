from fastapi import APIRouter
from app.api.endpoints import cameras, investigation, watchlists, alerts
from app.api import events

api_router = APIRouter()
api_router.include_router(cameras.router, prefix="/cameras", tags=["cameras"])
api_router.include_router(events.router)
api_router.include_router(investigation.router, prefix="/investigations", tags=["investigations"])
api_router.include_router(watchlists.router, prefix="/watchlists", tags=["watchlists"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
