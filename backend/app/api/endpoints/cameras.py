from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.core.database import get_db
from app.schemas.camera import CameraListResponse, SyncResult, CameraResponse
from app.repositories.camera import CameraRepository
from app.services.camera_service import CameraService
from app.services.streaming.manager import stream_manager
from app.models.camera import Camera

router = APIRouter()

@router.get("/", response_model=CameraListResponse)
async def list_cameras(db: AsyncSession = Depends(get_db)):
    repo = CameraRepository(db)
    cameras = await repo.get_all_cameras()
    return CameraListResponse(items=[CameraResponse.model_validate(c) for c in cameras])

@router.post("/sync", response_model=SyncResult)
async def sync_cameras(db: AsyncSession = Depends(get_db)):
    service = CameraService(db)
    result = await service.sync_cameras()
    return result

@router.get("/stream/status")
async def get_stream_manager_status():
    return stream_manager.get_aggregate_status()

@router.post("/{camera_id}/stream/start")
async def start_camera_stream(camera_id: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Camera).where(Camera.id == camera_id)
    result = await db.execute(stmt)
    camera = result.scalar_one_or_none()
    
    if not camera:
        raise HTTPException(status_code=404, detail="Camera not found")
        
    if not camera.rtsp_url:
        raise HTTPException(status_code=400, detail="Camera has no RTSP URL")
        
    stream_manager.start_camera(camera_id, camera.rtsp_url)
    return {"message": "Stream started"}

@router.post("/{camera_id}/stream/stop")
async def stop_camera_stream(camera_id: str):
    await stream_manager.stop_camera(camera_id)
    return {"message": "Stream stopped"}

@router.get("/{camera_id}/stream/health")
async def get_camera_stream_health(camera_id: str):
    return stream_manager.get_camera_health(camera_id)
