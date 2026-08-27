import abc
from typing import Tuple
import logging

logger = logging.getLogger("uvicorn.error")

class PlateOCR(abc.ABC):
    @abc.abstractmethod
    def load(self):
        pass

    @abc.abstractmethod
    def recognize(self, image) -> Tuple[str, float]:
        pass

class EasyOCREngine(PlateOCR):
    def __init__(self):
        self.reader = None
        self.loaded = False
        
    def load(self):
        import easyocr
        import torch
        # Disable verbose logging from EasyOCR
        import logging as sys_logging
        sys_logging.getLogger("easyocr").setLevel(sys_logging.ERROR)
        
        # Use English (which covers Latin alphabet and Arabic numerals for Indian plates)
        # Use GPU if available
        use_gpu = torch.cuda.is_available()
        self.reader = easyocr.Reader(['en'], gpu=use_gpu)
        self.loaded = True
        logger.info(f"EasyOCR loaded. GPU accelerated: {use_gpu}")
        
    def recognize(self, image) -> Tuple[str, float]:
        if not self.loaded:
            self.load()
            
        try:
            # easyocr returns a list of (bbox, text, prob)
            results = self.reader.readtext(image)
            
            if not results:
                return "", 0.0
                
            # Combine text if multiple detections (sometimes the plate is split into two lines)
            # Average the confidence
            text = " ".join([res[1] for res in results])
            confidence = sum([res[2] for res in results]) / len(results)
            
            return text, float(confidence)
            
        except Exception as e:
            logger.error(f"EasyOCR recognition failed: {e}")
            return "", 0.0
