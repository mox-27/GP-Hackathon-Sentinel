import uuid
import logging
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.event import IntelligenceEvent, VehicleObservation
from typing import Dict, Any

logger = logging.getLogger("sentinel.intelligence.processor")

class EventRepository:
    """Handles persistence of Intelligence events and observations."""
    def __init__(self, session_maker):
        self.session_maker = session_maker

    async def save_observation(self, observation: VehicleObservation):
        async with self.session_maker() as session:
            session.add(observation)
            await session.commit()

    async def save_event(self, event: IntelligenceEvent):
        async with self.session_maker() as session:
            session.add(event)
            await session.commit()
