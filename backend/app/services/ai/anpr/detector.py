import abc
import os
import cv2
import numpy as np
import logging
from typing import Tuple, Optional
from typing import Tuple, Optional
from app.services.ai.models import BoundingBox
from app.core.config import settings

logger = logging.getLogger("uvicorn.error")

class PlateDetectorModel(abc.ABC):
    @abc.abstractmethod
    def load(self):
        pass

    @abc.abstractmethod
    def detect(self, image) -> Tuple[Optional[BoundingBox], float]:
        pass

class YOLOPlateDetector(PlateDetectorModel):
    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path or settings.AI_PLATE_MODEL_PATH
        self.model = None
        self.loaded = False
        self.mock_mode = False
        
    def load(self):
        if not os.path.exists(self.model_path):
            logger.warning(f"Plate model {self.model_path} not found. Falling back to geometric heuristic (bottom center of vehicle).")
            self.mock_mode = True
            self.loaded = True
            return

        from ultralytics import YOLO
        import torch
        
        try:
            original_load = torch.load
            def safe_load(*args, **kwargs):
                kwargs['weights_only'] = False
                return original_load(*args, **kwargs)
            
            torch.load = safe_load
            self.model = YOLO(self.model_path)
            torch.load = original_load
            self.loaded = True
            logger.info(f"Loaded YOLO Plate Detector from {self.model_path}")
        except Exception as e:
            logger.error(f"Failed to load YOLO plate model: {e}")
            self.mock_mode = True
            self.loaded = True
            
    def detect(self, image: np.ndarray) -> Tuple[Optional[BoundingBox], float]:
        if not self.loaded:
            self.load()
            
        if self.mock_mode:
            # Fallback heuristic: guess the plate is in the bottom 30% of the vehicle crop, centered.
            h, w = image.shape[:2]
            if h < 20 or w < 20:
                return None, 0.0
            
            # 20% width, 15% height, centered horizontally, bottom 10%
            pw = int(w * 0.4)
            ph = int(h * 0.2)
            px = int((w - pw) / 2)
            py = int(h * 0.75)
            
            # Confidence is low because it's a heuristic
            return BoundingBox(x1=px, y1=py, x2=px+pw, y2=py+ph), 0.3
            
        try:
            import torch
            results = self.model(image, verbose=False)
            
            if not results or not results[0].boxes:
                return None, 0.0
                
            boxes = results[0].boxes
            max_conf_idx = torch.argmax(boxes.conf).item()
            
            coords = boxes.xyxy[max_conf_idx].cpu().numpy()
            conf = float(boxes.conf[max_conf_idx].cpu().numpy())
            
            x1, y1, x2, y2 = map(int, coords)
            return BoundingBox(x1=x1, y1=y1, x2=x2, y2=y2), conf
            
        except Exception as e:
            logger.error(f"Plate detection failed: {e}")
            return None, 0.0
