import time
import logging
from typing import Dict, Any, Optional, Tuple

logger = logging.getLogger("sentinel.intelligence.correlation")

class CrossCameraCorrelator:
    def __init__(self, correlation_window_seconds: float = 300.0):
        # Maps normalized_plate -> {"camera_id": "...", "timestamp": float}
        self.correlation_window_seconds = correlation_window_seconds
        self._recent_plates: Dict[str, Dict[str, Any]] = {}
        
    def check_correlation(self, normalized_plate: str, current_camera_id: str, current_time: float) -> Optional[Dict[str, Any]]:
        """
        Checks if the plate was recently seen on a different camera.
        Returns a dict with movement details if a correlation is found, otherwise None.
        """
        if not normalized_plate:
            return None
            
        self._cleanup(current_time)
        
        if normalized_plate in self._recent_plates:
            last_seen = self._recent_plates[normalized_plate]
            previous_camera = last_seen["camera_id"]
            previous_time = last_seen["timestamp"]
            
            # Update the record for future correlations
            self._recent_plates[normalized_plate] = {
                "camera_id": current_camera_id,
                "timestamp": current_time
            }
            
            # If it's a DIFFERENT camera, that's a movement event!
            if previous_camera != current_camera_id:
                time_delta = current_time - previous_time
                logger.info(f"[Correlator] VEHICLE_MOVEMENT DETECTED! Plate {normalized_plate} moved from Camera {previous_camera} to Camera {current_camera_id} in {time_delta:.1f}s")
                return {
                    "source_camera_id": previous_camera,
                    "destination_camera_id": current_camera_id,
                    "departure_time": previous_time,
                    "arrival_time": current_time,
                    "time_delta_seconds": time_delta,
                    "correlation_reason": "temporal_plate_match"
                }
                
            return None # Same camera, not a movement
            
        else:
            # First time seeing this plate in the active window
            self._recent_plates[normalized_plate] = {
                "camera_id": current_camera_id,
                "timestamp": current_time
            }
            return None

    def _cleanup(self, current_time: float):
        """Remove old plates that haven't been seen in the correlation window."""
        stale = [plate for plate, state in self._recent_plates.items() 
                 if (current_time - state["timestamp"]) > self.correlation_window_seconds]
        for plate in stale:
            del self._recent_plates[plate]
