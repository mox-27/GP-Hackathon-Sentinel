from fastapi import APIRouter
from app.api.endpoints import cameras
from app.api import events

api_router = APIRouter()
api_router.include_router(cameras.router, prefix="/cameras", tags=["cameras"])
api_router.include_router(events.router)

