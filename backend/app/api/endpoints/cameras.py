from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.camera import CameraListResponse, SyncResult, CameraResponse
from app.repositories.camera import CameraRepository
from app.services.camera_service import CameraService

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
