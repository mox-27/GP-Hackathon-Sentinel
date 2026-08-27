import time
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger("sentinel.intelligence.deduplicator")

class Deduplicator:
    def __init__(self, ttl_seconds: float = 30.0):
        # Maps track_id -> {"plate": "...", "last_seen": timestamp, "highest_confidence": float}
        self.ttl_seconds = ttl_seconds
        self._active_tracks: Dict[int, Dict[str, Any]] = {}
        
    def should_process(self, track_id: int, normalized_plate: Optional[str], confidence: float, current_time: float) -> bool:
        """
        Returns True if this is a NEW significant observation for the given track.
        Returns False if it's just a duplicate observation of the same plate on the same track.
        """
        self._cleanup(current_time)
        
        if track_id not in self._active_tracks:
            # First time seeing this track, definitely process it.
            self._active_tracks[track_id] = {
                "plate": normalized_plate,
                "last_seen": current_time,
                "highest_confidence": confidence
            }
            return True
            
        track_state = self._active_tracks[track_id]
        
        # If it's the exact same plate, we suppress it as a duplicate event,
        # but we can update our tracked peak confidence and timestamp.
        if track_state["plate"] == normalized_plate:
            track_state["last_seen"] = current_time
            if confidence > track_state["highest_confidence"]:
                track_state["highest_confidence"] = confidence
            return False
            
        # If the plate CHANGED (e.g., OCR initially got it wrong, and now got a better read),
        # we might want to emit a new event or just update the state.
        # For this spec, a contradictory plate on the same track is logged as uncertainty.
        logger.info(f"[Deduplicator] Track {track_id} plate changed from {track_state['plate']} to {normalized_plate}!")
        track_state["plate"] = normalized_plate
        track_state["last_seen"] = current_time
        track_state["highest_confidence"] = confidence
        return True

    def _cleanup(self, current_time: float):
        """Remove old tracks that haven't been seen in TTL seconds."""
        stale = [tid for tid, state in self._active_tracks.items() 
                 if (current_time - state["last_seen"]) > self.ttl_seconds]
        for tid in stale:
            del self._active_tracks[tid]
