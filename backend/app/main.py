from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.router import api_router
from app.services.intelligence.processor import event_processor
from app.services.streaming.manager import stream_manager
from sqlalchemy.future import select
from sqlalchemy import text
from app.core.database import AsyncSessionLocal

@asynccontextmanager
async def lifespan(app: FastAPI):
    event_processor.start()
    yield
    event_processor.stop()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    lifespan=lifespan
)

# Development CORS configuration
if settings.APP_ENV == "development":
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"], # In development, allow all origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix="/api")

@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "streaming": stream_manager.get_aggregate_status()
    }

@app.get("/ready")
async def ready_check():
    try:
        # Check Database
        async with AsyncSessionLocal() as session:
            await session.execute(text("SELECT 1"))
            
        # Return 200 OK
        return {"status": "ready", "database": "connected"}
    except Exception as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=503, detail=f"Service unavailable: {e}")
