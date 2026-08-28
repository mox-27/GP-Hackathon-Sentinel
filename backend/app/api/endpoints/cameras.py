from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.core.database import get_db
from app.schemas.camera import CameraListResponse, SyncResult, CameraResponse
from app.repositories.camera import CameraRepository
from app.services.camera_service import CameraService
from app.services.streaming.manager import stream_manager
from app.models.camera import Camera
import cv2
import asyncio
from app.api.deps import require_role

router = APIRouter()

@router.get("/", response_model=CameraListResponse, dependencies=[Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))])
async def list_cameras(db: AsyncSession = Depends(get_db)):
    repo = CameraRepository(db)
    cameras = await repo.get_all_cameras()
    
    items = []
    for c in cameras:
        c_resp = CameraResponse.model_validate(c)
        health = stream_manager.get_camera_health(c.id)
        if health.get("status") != "not_managed":
            c_resp.stream_status = health.get("state")
            if c_resp.stream_status == "RUNNING":
                c_resp.live = True
            else:
                c_resp.live = False
        
        items.append(c_resp)
        
    return CameraListResponse(items=items)

@router.post("/sync", response_model=SyncResult, dependencies=[Depends(require_role(["ADMIN"]))])
async def sync_cameras(db: AsyncSession = Depends(get_db)):
    service = CameraService(db)
    result = await service.sync_cameras()
    return result

@router.post("/demo-setup", dependencies=[Depends(require_role(["ADMIN"]))])
async def setup_demo(db: AsyncSession = Depends(get_db)):
    # Inject a deterministic demo camera for hackathon presentation
    demo_cam = Camera(
        id="demo-001",
        name="Demo Highway Cam",
        location="Intersection 42",
        rtsp_url="https://raw.githubusercontent.com/intel-iot-devkit/sample-videos/master/person-bicycle-car-detection.mp4",
        status="ACTIVE"
    )
    repo = CameraRepository(db)
    # This acts as an upsert in most DBs, but let's just use the repo's upsert method
    from app.schemas.camera import SentinelCameraDTO
    dto = SentinelCameraDTO(
        id="demo-001",
        name="Demo Highway Cam",
        location="Intersection 42",
        rtsp_url="https://raw.githubusercontent.com/intel-iot-devkit/sample-videos/master/person-bicycle-car-detection.mp4"
    )
    await repo.upsert_cameras([dto])
    return {"message": "Demo camera demo-001 injected successfully"}

@router.get("/stream/status", dependencies=[Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))])
async def get_stream_manager_status():
    return stream_manager.get_aggregate_status()

@router.post("/{camera_id}/stream/start", dependencies=[Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR"]))])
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

@router.post("/{camera_id}/stream/stop", dependencies=[Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR"]))])
async def stop_camera_stream(camera_id: str):
    await stream_manager.stop_camera(camera_id)
    return {"message": "Stream stopped"}

@router.get("/{camera_id}/stream/health", dependencies=[Depends(require_role(["ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"]))])
async def get_camera_stream_health(camera_id: str):
    return stream_manager.get_camera_health(camera_id)

async def frame_generator(camera_id: str, annotated: bool = False):
    worker = stream_manager.get_worker(camera_id)
    if not worker:
        return
        
    while True:
        if annotated:
            async with worker.new_annotated_frame_cond:
                await worker.new_annotated_frame_cond.wait()
                frame = worker.latest_annotated_frame
        else:
            async with worker.new_frame_cond:
                await worker.new_frame_cond.wait()
                frame = worker.latest_frame
            
        if frame is None:
            continue
            
        # Encode to JPEG
        ret, buffer = cv2.imencode('.jpg', frame.data)
        if not ret:
            continue
            
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@router.get("/{camera_id}/stream")
async def get_camera_stream(camera_id: str, annotated: bool = False):
    worker = stream_manager.get_worker(camera_id)
    if not worker or worker.state.value != "RUNNING":
        raise HTTPException(status_code=404, detail="Camera stream not found or not running")
        
    return StreamingResponse(frame_generator(camera_id, annotated), media_type="multipart/x-mixed-replace; boundary=frame")
