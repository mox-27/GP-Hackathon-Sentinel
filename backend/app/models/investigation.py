from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Watchlist(Base):
    __tablename__ = "watchlists"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    status = Column(String, default="ACTIVE") # ACTIVE, INACTIVE
    created_by = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    entries = relationship("WatchlistEntry", back_populates="watchlist", cascade="all, delete-orphan", lazy="selectin")

class WatchlistEntry(Base):
    __tablename__ = "watchlist_entries"
    
    id = Column(String, primary_key=True, index=True)
    watchlist_id = Column(String, ForeignKey("watchlists.id"), index=True)
    normalized_plate = Column(String, index=True)
    description = Column(String, nullable=True)
    status = Column(String, default="ACTIVE") # ACTIVE, INACTIVE
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    watchlist = relationship("Watchlist", back_populates="entries")

class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(String, primary_key=True, index=True)
    rule_id = Column(String) # For now, can be a static string like "RULE-1"
    event_id = Column(String, index=True)
    timestamp = Column(DateTime(timezone=True), index=True)
    severity = Column(String) # e.g. HIGH, MEDIUM, LOW
    status = Column(String, default="NEW", index=True) # NEW, ACKNOWLEDGED, RESOLVED, DISMISSED
    message = Column(String)
    plate = Column(String, index=True)
    camera = Column(String, index=True)
    confidence = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True) # E.g., the mock user ID/role
    action = Column(String, index=True)
    target_type = Column(String, index=True) # e.g. WATCHLIST, ALERT
    target_id = Column(String, index=True)
    details = Column(String, nullable=True) # Can store JSON strings if needed
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
