from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List

class SentinelCameraDTO(BaseModel):
    id: str
    number: Optional[int] = None
    name: Optional[str] = None
    location: Optional[str] = None
    
    live: Optional[bool] = None
    codec: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    fps: Optional[float] = None
    bitrate_kbps: Optional[int] = None
    bits_per_pixel: Optional[float] = None
    
    rtsp_url: Optional[str] = None
    webrtc_url: Optional[str] = None
    hls_live_url: Optional[str] = None
    
    model_config = ConfigDict(extra='ignore')

class SentinelIngestResponse(BaseModel):
    cameras: List[SentinelCameraDTO]

class CameraResponse(BaseModel):
    id: str
    number: Optional[int] = None
    name: Optional[str] = None
    location: Optional[str] = None
    live: Optional[bool] = None
    stream_status: Optional[str] = None
    codec: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    fps: Optional[float] = None
    
    model_config = ConfigDict(from_attributes=True)

class CameraListResponse(BaseModel):
    items: List[CameraResponse]

class SyncResult(BaseModel):
    total: int
    inserted: int
    updated: int
    invalid: int
    warnings: List[str] = Field(default_factory=list)
