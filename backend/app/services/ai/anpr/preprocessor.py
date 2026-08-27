import cv2
import numpy as np

class PlatePreprocessor:
    def __init__(self, target_height=64):
        self.target_height = target_height
        
    def process(self, crop: np.ndarray) -> np.ndarray:
        if crop is None or crop.size == 0:
            return crop
            
        # Resize maintaining aspect ratio
        h, w = crop.shape[:2]
        if h == 0:
            return crop
            
        aspect = w / h
        new_w = int(self.target_height * aspect)
        
        if new_w <= 0:
            return crop
            
        resized = cv2.resize(crop, (new_w, self.target_height), interpolation=cv2.INTER_CUBIC)
        
        # Grayscale
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        
        # CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        enhanced = clahe.apply(gray)
        
        # Basic denoising
        denoised = cv2.fastNlMeansDenoising(enhanced, None, 10, 7, 21)
        
        return denoised
