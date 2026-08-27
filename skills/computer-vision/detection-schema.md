# Detection Schema Skill

## Purpose

Define the normalized computer-vision output used by the Sentinel platform.

The rest of the application must not depend directly on YOLO-specific output formats.

---

# 1. Pipeline

Frame
    ↓
Detector
    ↓
Raw Model Output
    ↓
Detection Normalizer
    ↓
Normalized Detection

---

# 2. Detection Object

A normalized detection should contain, where applicable:

- detection_id
- camera_id
- stream_session_id
- timestamp
- pts
- timestamp_source
- frame_number
- class_id
- class_name
- confidence
- bounding_box

---

# 3. Bounding Box

Use:

x1
y1
x2
y2

Coordinates must have a clearly documented coordinate space.

Example:

original frame coordinates

Do not mix:

- model-input coordinates
- resized coordinates
- original-frame coordinates

---

# 4. Coordinate Conversion

If the model processes:

1280 × 720

while the original frame is:

1920 × 1080

detections must be converted back correctly when required.

Never silently mix coordinate systems.

---

# 5. Confidence

Always preserve the model confidence.

Do not round excessively.

Example:

0.8734

should not become:

0.9

unless presentation formatting explicitly requires it.

---

# 6. Class Information

Preserve:

- class ID
- normalized class name

Do not scatter model-specific class IDs across the codebase.

---

# 7. Vehicle Classes

The initial vehicle-focused system may support:

- car
- motorcycle
- bus
- truck

The actual model class mapping must be centralized.

---

# 8. Detection Identity

A detection ID identifies one model output.

It must NOT be treated as:

- vehicle identity
- track identity
- license plate
- person identity

---

# 9. Track Identity

When tracking is added, a detection may reference:

track_id

The distinction remains:

detection_id
≠
track_id
≠
vehicle_identity

---

# 10. Camera Identity

Every detection must contain:

camera_id

Never infer camera identity from:

- name
- location
- stream URL

---

# 11. Stream Session

Every detection should retain:

stream_session_id

This prevents detections from different stream connection lifecycles being incorrectly treated as one continuous sequence.

---

# 12. Timestamp

Prefer the Phase 3 source timestamp/PTS.

Do not generate a new timestamp using:

datetime.now()

as the primary detection timestamp.

---

# 13. Serialization

The normalized detection model must be serializable for future:

- event processing
- ANPR
- database storage
- message queues

Do not make it dependent on OpenCV, Ultralytics, PyTorch, or another model library.

---

# 14. Validation

Validate:

- confidence range
- bounding box
- class name
- camera ID
- stream session
- timestamp

Invalid model output must not enter the downstream pipeline.

---

# 15. Phase Boundary

This skill defines the data contract.

It does not implement:

- ANPR
- OCR
- watchlists
- alerts
- cross-camera identity