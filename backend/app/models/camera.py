from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class Camera(Base):
    __tablename__ = "cameras"

    id = Column(String, primary_key=True, index=True)
    number = Column(Integer, nullable=True)
    name = Column(String, nullable=True)
    location = Column(String, nullable=True)
    
    sentinel_live = Column(Boolean, nullable=True)
    sentinel_codec = Column(String, nullable=True)
    sentinel_width = Column(Integer, nullable=True)
    sentinel_height = Column(Integer, nullable=True)
    sentinel_fps = Column(Float, nullable=True)
    sentinel_bitrate_kbps = Column(Integer, nullable=True)
    sentinel_bits_per_pixel = Column(Float, nullable=True)
    
    rtsp_url = Column(String, nullable=True)
    webrtc_url = Column(String, nullable=True)
    hls_live_url = Column(String, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
