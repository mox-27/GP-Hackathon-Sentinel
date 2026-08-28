import abc
import uuid
import time
from typing import List, Tuple, Dict
from app.services.ai.models import Detection, Track, BoundingBox, TrackState
from app.services.streaming.models import Frame
from app.core.config import settings

class TrackManager:
    def __init__(self, max_lost_seconds: float = 2.0):
        self.tracks: Dict[str, Track] = {}
        self.max_lost_seconds = max_lost_seconds

    def update(self, frame: Frame, active_observations: List[dict]) -> List[Track]:
        current_time = frame.timestamp
        seen_ids = set()
        output_tracks = []

        for obs in active_observations:
            tid = obs['track_id']
            seen_ids.add(tid)
            if tid not in self.tracks:
                t = Track(
                    track_id=tid,
                    camera_id=frame.camera_id,
                    stream_session_id=frame.stream_session_id,
                    class_name=obs['class_name'],
                    current_bbox=obs['bbox'],
                    confidence=obs['conf'],
                    first_seen=current_time,
                    last_seen=current_time,
                    frame_count=1,
                    state=TrackState.NEW
                )
                self.tracks[tid] = t
                output_tracks.append(t)
            else:
                t = self.tracks[tid]
                t.current_bbox = obs['bbox']
                t.confidence = obs['conf']
                t.last_seen = current_time
                t.frame_count += 1
                t.state = TrackState.ACTIVE
                output_tracks.append(t)

        # Handle LOST / ENDED
        for tid in list(self.tracks.keys()):
            if tid not in seen_ids:
                t = self.tracks[tid]
                time_since_seen = current_time - t.last_seen
                
                if time_since_seen > self.max_lost_seconds:
                    t.state = TrackState.ENDED
                    output_tracks.append(t)
                    del self.tracks[tid]
                else:
                    t.state = TrackState.LOST
                    output_tracks.append(t)

        return output_tracks

class DetectorModel(abc.ABC):
    @abc.abstractmethod
    def load(self):
        pass

    @abc.abstractmethod
    def infer(self, frame: Frame) -> Tuple[List[Detection], List[Track]]:
        pass
        
    @abc.abstractmethod
    def health(self) -> dict:
        pass

class YOLODetector(DetectorModel):
    def __init__(self):
        self.model_path = settings.AI_MODEL_PATH
        self.device = settings.AI_DEVICE
        self.conf = settings.AI_CONFIDENCE_THRESHOLD
        self.model = None
        self.loaded = False
        self.last_inference = None
        self.error_count = 0
        self.track_manager = TrackManager(max_lost_seconds=2.0)
        
        # COCO mapping for vehicles
        self.vehicle_classes = {
            2: "car",
            3: "motorcycle",
            5: "bus",
            7: "truck"
        }
        
    def load(self):
        from ultralytics import YOLO
        import torch
        from ultralytics import YOLO
        
        try:
            original_load = torch.load
            def safe_load(*args, **kwargs):
                kwargs['weights_only'] = False
                return original_load(*args, **kwargs)
            
            torch.load = safe_load
            self.model = YOLO(self.model_path)
            torch.load = original_load
            
            # Map device strictly if passed
            # Ultralytics uses 'cpu', 'cuda:0', etc.
            if self.device and self.device.lower() != "auto":
                self.model.to(self.device)
                
            self.loaded = True
        except Exception as e:
            self.error_count += 1
            raise RuntimeError(f"Failed to load YOLO model: {e}")
            
    def infer(self, frame: Frame) -> Tuple[List[Detection], List[Track]]:
        if not self.loaded:
            self.load()
            
        try:
            kwargs = {
                "source": frame.data,
                "conf": self.conf,
                "classes": list(self.vehicle_classes.keys()),
                "persist": True,
                "tracker": "bytetrack.yaml",
                "verbose": False
            }
            if self.device and self.device.lower() != "auto":
                kwargs["device"] = self.device
                
            results = self.model.track(**kwargs)
            self.last_inference = time.time()
            
            return self._normalize(results[0], frame)
        except Exception as e:
            self.error_count += 1
            raise RuntimeError(f"Inference failed: {e}")

    def _normalize(self, result, frame: Frame) -> Tuple[List[Detection], List[Track]]:
        detections = []
        active_obs = []
        
        if result.boxes:
            for box in result.boxes:
                coords = box.xyxy[0].cpu().numpy()
                x1, y1, x2, y2 = map(int, coords)
                
                conf = float(box.conf[0].cpu().numpy())
                cls_id = int(box.cls[0].cpu().numpy())
                cls_name = self.vehicle_classes.get(cls_id, "unknown")
                
                bbox = BoundingBox(x1=x1, y1=y1, x2=x2, y2=y2)
                
                det_id = str(uuid.uuid4())
                detection = Detection(
                    detection_id=det_id,
                    camera_id=frame.camera_id,
                    stream_session_id=frame.stream_session_id,
                    timestamp=frame.timestamp,
                    pts=frame.pts,
                    timestamp_source=frame.timestamp_source,
                    frame_number=frame.frame_number,
                    class_id=cls_id,
                    class_name=cls_name,
                    confidence=conf,
                    bounding_box=bbox
                )
                detections.append(detection)
                
                if box.is_track and box.id is not None:
                    track_id = f"{frame.stream_session_id}-{int(box.id[0].cpu().numpy())}"
                    active_obs.append({
                        "track_id": track_id,
                        "bbox": bbox,
                        "conf": conf,
                        "class_name": cls_name
                    })

        tracks = self.track_manager.update(frame, active_obs)
        return detections, tracks
        
    def health(self) -> dict:
        return {
            "loaded": self.loaded,
            "model_name": self.model_path,
            "device": self.device,
            "last_inference": self.last_inference,
            "error_count": self.error_count
        }
