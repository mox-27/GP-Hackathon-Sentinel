import asyncio
import logging
from app.services.ai.detector import YOLODetector
from app.services.ai.anpr.detector import YOLOPlateDetector
from app.services.ai.anpr.ocr import EasyOCREngine

logger = logging.getLogger("uvicorn.error")

class ModelRegistry:
    _instance = None
    _lock = asyncio.Lock()
    
    def __init__(self):
        self.detector = YOLODetector()
        self.plate_detector = YOLOPlateDetector()
        self.ocr_engine = EasyOCREngine()
        self.loaded = False

    @classmethod
    async def get_instance(cls):
        if cls._instance is None:
            async with cls._lock:
                if cls._instance is None:
                    cls._instance = cls()
                    
        instance = cls._instance
        if not instance.loaded:
            async with cls._lock:
                if not instance.loaded:
                    try:
                        logger.info("Loading AI Models into memory globally...")
                        await asyncio.to_thread(instance.detector.load)
                        await asyncio.to_thread(instance.plate_detector.load)
                        await asyncio.to_thread(instance.ocr_engine.load)
                        instance.loaded = True
                        logger.info("Global AI Models loaded successfully.")
                    except Exception as e:
                        logger.error(f"Failed to load global AI models: {e}")
                        
        return instance

model_registry = ModelRegistry()
