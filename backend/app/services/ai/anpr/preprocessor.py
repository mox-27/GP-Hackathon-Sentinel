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
        
        # We previously applied Grayscale, CLAHE, and Denoising here.
        # However, EasyOCR has its own internal contrast and binarization filters 
        # which usually outperform aggressive manual CV2 CLAHE/Denoising that can wash out text.
        # We will return the resized BGR crop directly to let EasyOCR handle the color channels natively.
        
        return resized
