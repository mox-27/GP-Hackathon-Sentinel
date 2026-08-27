from sqlalchemy import Column, String, Integer, Float, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class VehicleObservation(Base):
    """
    Structured tracking history bridging the gap between raw AI results and higher-level events.
    """
    __tablename__ = "vehicle_observations"

    observation_id = Column(String, primary_key=True, index=True)
    camera_id = Column(String, index=True)
    stream_session_id = Column(String, index=True)
    track_id = Column(Integer, index=True)
    timestamp = Column(DateTime(timezone=True), index=True)
    
    vehicle_class = Column(String, nullable=True)
    
    plate = Column(String, nullable=True)
    normalized_plate = Column(String, index=True, nullable=True)
    
    detection_confidence = Column(Float, nullable=True)
    plate_detection_confidence = Column(Float, nullable=True)
    ocr_confidence = Column(Float, nullable=True)
    association_confidence = Column(Float, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class IntelligenceEvent(Base):
    """
    Normalized intelligence events like VEHICLE_OBSERVED, VEHICLE_MOVEMENT, CAMERA_TRANSITION.
    """
    __tablename__ = "intelligence_events"

    event_id = Column(String, primary_key=True, index=True)
    event_type = Column(String, index=True)
    camera_id = Column(String, index=True)
    stream_session_id = Column(String, index=True)
    track_id = Column(Integer, nullable=True)
    timestamp = Column(DateTime(timezone=True), index=True)
    
    source = Column(String) # e.g. "ANPR", "CORRELATOR"
    
    payload = Column(JSON, default=dict)
    
    schema_version = Column(Integer, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
