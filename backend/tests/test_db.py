import pytest
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from app.core.config import settings

@pytest.mark.asyncio
async def test_database_connection():
    engine = create_async_engine(settings.DATABASE_URL)
    try:
        async with engine.connect() as conn:
            # Check DB connection
            result = await conn.execute(text("SELECT 1"))
            assert result.scalar() == 1
            
            # Check PostGIS extension
            result = await conn.execute(text("SELECT PostGIS_Version();"))
            version = result.scalar()
            assert version is not None
            assert "POSTGIS=" in version
    finally:
        await engine.dispose()
