# Object Detection Skill

## Purpose

Define the engineering standards for object detection in the Sentinel CCTV Intelligence Platform.

The detection system consumes decoded CCTV frames from the existing stream-processing layer and produces normalized detection objects.

---

## Detection Pipeline

Decoded Frame
    ↓
Frame Preprocessing
    ↓
Object Detection Model
    ↓
Confidence Filtering
    ↓
Class Filtering
    ↓
Bounding Box Conversion
    ↓
Normalized Detection Object

---

## Model Architecture

Use a YOLO-family object detector through an abstraction layer.

The rest of the application must NOT depend directly on a specific YOLO implementation.

Use a model adapter such as:

Detector
├── load()
├── detect(frame)
└── health()

The implementation must allow the detector model to be replaced later.

---

## Internal Detection Object

Convert model-specific output into a project-level detection object.

Minimum fields:

- detection_id
- camera_id
- stream_session_id
- timestamp
- pts
- class_id
- class_name
- confidence
- bbox
- frame_reference

Bounding box:

x1
y1
x2
y2

---

## Vehicle Classes

The initial use case prioritizes vehicles.

Support relevant vehicle categories such as:

- car
- motorcycle
- bus
- truck

The exact model class IDs must be centralized.

Never scatter model-specific class IDs throughout the codebase.

---

## Confidence

Confidence must always be preserved.

Use configurable thresholds.

Example:

DETECTION_CONFIDENCE_THRESHOLD=0.40

Do not hard-code thresholds in multiple locations.

---

## Preprocessing

Preprocessing may include:

- resizing
- normalization
- color conversion
- tensor conversion

The original frame metadata must remain associated with the processed frame.

Do not lose:

- camera_id
- timestamp
- PTS
- stream_session_id

during preprocessing.

---

## Bounding Boxes

Validate bounding boxes before creating a detection.

Ensure:

x1 < x2
y1 < y2

Clamp coordinates to the frame boundaries when necessary.

Do not allow invalid coordinates to propagate downstream.

---

## Timestamp

The detection timestamp must originate from the stream-processing layer.

Do not use:

datetime.now()

as the primary detection timestamp.

Preserve PTS whenever available.

---

## Camera Identity

Every detection must retain the originating camera ID.

Never infer camera identity from:

- camera name
- location
- stream URL

when a stable camera ID is available.

---

## Error Handling

Handle:

- invalid frames
- model loading errors
- inference errors
- malformed model output
- unsupported frame formats

One bad frame must not terminate the complete AI service.

---

## Testing

Test:

- valid frame
- invalid frame
- confidence filtering
- class filtering
- bounding box validation
- coordinate conversion
- timestamp propagation
- camera ID propagation
- model output conversion

Use mocked/model-independent tests where possible.

---

## Do Not Implement

This skill does NOT cover:

- ANPR
- OCR
- watchlists
- alerts
- cross-camera identity
- GIS
- dashboard

Those belong to later phases.