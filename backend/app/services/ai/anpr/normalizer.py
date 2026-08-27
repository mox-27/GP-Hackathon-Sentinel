import re
from typing import Tuple
from app.services.ai.anpr.models import PlateValidation

class PlateNormalizer:
    # Generous regex for Indian plates:
    # Starts with 2 letters (State code)
    # Followed by 1-2 digits (RTO code)
    # Followed by 0-3 letters (Series)
    # Followed by 1-4 digits (Number)
    INDIAN_PLATE_PATTERN = re.compile(r"^[A-Z]{2}[0-9]{1,2}[A-Z]{0,3}[0-9]{1,4}$")
    
    def normalize(self, raw_text: str) -> Tuple[str, PlateValidation]:
        if not raw_text:
            return "", PlateValidation.INVALID
            
        # 1. Strip whitespace and uppercase
        cleaned = re.sub(r"\s+", "", raw_text).upper()
        
        # 2. Strip non-alphanumeric
        cleaned = re.sub(r"[^A-Z0-9]", "", cleaned)
        
        if not cleaned:
            return "", PlateValidation.INVALID
            
        # 3. Format validation
        if self.INDIAN_PLATE_PATTERN.match(cleaned):
            return cleaned, PlateValidation.VALID
            
        # If it's alphanumeric and length is between 6 and 10, it might be possibly valid
        if 6 <= len(cleaned) <= 10:
            return cleaned, PlateValidation.POSSIBLY_VALID
            
        return cleaned, PlateValidation.INVALID
