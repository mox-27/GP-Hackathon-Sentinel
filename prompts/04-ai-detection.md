# Phase 4 — AI Detection & Object Tracking

## Role

You are the senior computer-vision engineer implementing Phase 4 of the Sentinel Gujarat Police CCTV Intelligence Platform.

The system already has:

- Phase 1 — Sentinel Camera Discovery
- Phase 2 — RTSP Ingestion & Frame Decoding
- Phase 3 — Multi-Camera Stream Manager

Your task is to add the first AI intelligence layer.

Before making changes, read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/04-ai-detection.md

Read the relevant skills:

Architecture:

- skills/architecture/system-architecture.md
- skills/architecture/service-boundaries.md

Backend:

- skills/backend/fastapi.md
- skills/backend/error-handling.md

Streaming:

- skills/streaming/stream-manager.md
- skills/streaming/camera-worker.md
- skills/streaming/frame-queue.md
- skills/streaming/backpressure.md
- skills/streaming/resource-management.md
- skills/streaming/multi-camera-reliability.md
- skills/streaming/frame-decoding.md
- skills/streaming/timestamps-pts.md

Computer Vision:

- skills/computer-vision/object-detection.md
- skills/computer-vision/object-tracking.md
- skills/computer-vision/frame-processing.md
- skills/computer-vision/detection-schema.md
- skills/computer-vision/model-management.md
- skills/computer-vision/cv-performance.md

Testing:

- skills/testing/testing-strategy.md

First inspect the existing Phase 1–3 implementation.

Do not overwrite working streaming infrastructure.

---

# 1. Objective

Add vehicle/object detection and temporal tracking to the Phase 3 frame pipeline.

Target:

Phase 3 Frame
    ↓
Frame Sampler
    ↓
AI Detector
    ↓
Detection Normalizer
    ↓
Object Tracker
    ↓
Tracked Object
    ↓
Normalized AI Output

The AI layer must consume the existing Phase 3 frame interface.

It must NOT know how RTSP or FFmpeg works.

---

# 2. Critical Scope Boundary

Implement:

- frame sampling for inference
- YOLO-family object detection
- vehicle class filtering
- confidence filtering
- bounding-box normalization
- object tracking
- track lifecycle
- detection metadata
- AI performance metrics
- model configuration
- detection output interface
- basic AI health information

Do NOT implement:

- ANPR
- OCR
- license plate detection
- license plate recognition
- watchlists
- alerts
- cross-camera identity
- vehicle search
- GIS
- evidence management
- face recognition
- person identification
- Kafka
- Redis
- Kubernetes

---

# 3. Reuse Phase 3

Do NOT create a second streaming pipeline.

Use:

Phase 3 Stream Manager
        ↓
Camera Worker
        ↓
Frame Queue
        ↓
AI Processor

Do not reconnect to RTSP from the AI layer.

Do not create FFmpeg processes from the AI layer.

---

# 4. AI Processor

Create a clear AI processing component.

Conceptually:

AIProcessor
    ├── frame sampling
    ├── detector
    ├── normalization
    └── tracker

Keep model-specific code isolated.

---

# 5. Frame Sampling

Do not run inference on every decoded frame by default.

Example:

Stream:

25 FPS

AI:

5 FPS

This means:

25 FPS decoded
        ↓
5 FPS selected for inference

The stream itself remains unchanged.

---

# 6. Sampling Configuration

Make inference rate configurable.

Example:

AI_INFERENCE_FPS=5

Do not hard-code the inference rate.

---

# 7. Sampling Strategy

Start with a simple time-based or fixed-rate sampling strategy.

The selected frame must preserve:

- camera_id
- stream_session_id
- PTS
- timestamp
- frame number
- original dimensions

Do not create a new timestamp merely because a frame was selected.

---

# 8. YOLO Detector

Use a YOLO-family object detector behind an application-level detector abstraction.

Do not make the rest of the code depend directly on:

- Ultralytics
- PyTorch
- YOLO-specific result objects

The architecture should allow the detector implementation to be replaced later.

---

# 9. Model Loading

Load the model once.

Do NOT do:

for frame:
    load_model()
    infer(frame)

Correct:

startup:
    load_model()

processing:
    infer(frame)

---

# 10. Model Configuration

Centralize:

- model path
- model version
- device
- confidence threshold
- IoU threshold
- input size
- inference FPS

Use environment/application configuration.

---

# 11. Device

Support:

CPU

and where available:

CUDA

Allow:

AI_DEVICE=auto

Do not require CUDA for development.

---

# 12. Model Classes

Initially focus on vehicle-related classes.

Support relevant classes such as:

- car
- motorcycle
- bus
- truck

The exact model class mapping must be centralized.

Do not scatter numeric class IDs through the codebase.

---

# 13. Confidence Threshold

Use a configurable confidence threshold.

Example:

AI_CONFIDENCE_THRESHOLD=0.40

This is a development starting point, not a permanent accuracy guarantee.

Do not claim that a particular threshold is optimal without evaluation.

---

# 14. Bounding Boxes

Normalize model output into:

x1
y1
x2
y2

Coordinates must correspond to the original frame coordinate space when required downstream.

Validate:

x1 < x2
y1 < y2

Clamp coordinates to valid frame boundaries where appropriate.

---

# 15. Detection Object

Every normalized detection should contain, where available:

- detection_id
- camera_id
- stream_session_id
- timestamp
- PTS
- timestamp_source
- frame_number
- class_id
- class_name
- confidence
- bounding_box

Do not expose raw YOLO result objects outside the detector adapter.

---

# 16. Detection Identity

A detection is one observation in one frame.

Therefore:

detection_id

must NOT be interpreted as:

- vehicle identity
- track identity
- license plate
- permanent identity

---

# 17. Object Tracking

Add temporal tracking after detection.

Pipeline:

Frame
 ↓
Detection
 ↓
Tracker
 ↓
Track

The tracker associates detections across frames.

---

# 18. Track ID

A track ID represents temporal continuity within a camera/stream session.

It is NOT a permanent vehicle identity.

Therefore:

track_id ≠ vehicle_id

and:

track_id ≠ license_plate

---

# 19. Track Isolation

Tracking must be isolated by:

camera_id
+
stream_session_id

Never allow tracks from:

Camera 6

to interact with:

Camera 13

---

# 20. Track Lifecycle

Use a lifecycle similar to:

NEW
 ↓
ACTIVE
 ↓
LOST
 ↓
ENDED

Temporary missed detections should not immediately terminate a track.

Use configurable tracker parameters.

---

# 21. Cross-Camera Tracking

DO NOT implement cross-camera tracking.

A vehicle moving:

Camera 6
→ Camera 13

must not automatically be considered the same vehicle in Phase 4.

Cross-camera identity/correlation belongs to a later phase and will primarily depend on stronger identity signals such as ANPR.

---

# 22. Track Object

A normalized track may contain:

- track_id
- camera_id
- stream_session_id
- class_name
- current_bbox
- confidence
- first_seen
- last_seen
- frame_count
- state

Do not store complete frame histories inside each track.

---

# 23. Track History

Keep only the minimum history required for:

- tracker operation
- debugging
- later event generation

Do not create an unbounded in-memory history.

---

# 24. Frame Metadata

AI processing must preserve:

- camera_id
- stream_session_id
- PTS
- timestamp
- timestamp_source
- width
- height
- frame number

Do not strip metadata during preprocessing.

---

# 25. Original Resolution

The model may process resized input.

Example:

Original:

2560 × 1440

Model input:

1280 × 720

The normalized detection coordinates must be correctly mapped back to the original frame coordinate system where required.

---

# 26. Color Conversion

Use one clearly defined model input format.

Avoid repeated conversions such as:

BGR
→ RGB
→ BGR
→ RGB

unless required.

---

# 27. AI Queue

The AI processing layer must not create unlimited queues.

Use bounded buffering.

If AI processing is slower than the incoming frame rate:

- maintain bounded memory
- prefer recent frames
- drop stale frames according to documented policy
- record dropped-frame metrics

Do not allow latency to grow without bound.

---

# 28. AI Backpressure

Measure:

- incoming frame FPS
- sampled frame FPS
- inference FPS
- queue depth
- inference latency
- end-to-end latency
- dropped frames

If:

incoming rate > AI processing rate

the system must remain bounded.

---

# 29. Multi-Camera AI

The AI system must support multiple camera workers.

Do not create one global mutable tracker.

Each camera/stream session requires isolated tracking state.

---

# 30. Model Sharing

Where hardware permits, avoid loading duplicate copies of the same model unnecessarily.

However, do not sacrifice camera isolation or correctness merely to optimize model memory.

Measure before introducing complex shared inference scheduling.

---

# 31. AI Failure Isolation

A model/inference failure must not terminate all camera streaming.

Example:

Camera 6 AI failure

must not terminate:

Camera 13 stream
Camera 26 stream

The streaming layer must remain operational.

---

# 32. Error Handling

Handle:

- missing model
- model loading failure
- inference exception
- invalid frame
- unsupported input format
- GPU memory failure
- tracker failure

Log the failure with:

- camera ID
- stream session ID
- model version

where available.

---

# 33. Model Health

Provide basic model health information:

- loaded
- model name
- model version
- device
- last inference
- inference error count

Do not expose internal model paths unnecessarily through public APIs.

---

# 34. AI Metrics

Measure:

- inference FPS
- inference latency
- detections per frame
- tracks active
- frames sampled
- frames skipped
- frames dropped
- model errors
- tracker errors
- CPU
- GPU memory where available

Do not claim performance without measurement.

---

# 35. Detection Persistence

Do not immediately build a large permanent detection database unless required by SPEC.md.

The primary Phase 4 goal is a stable normalized AI output.

If persistence is required by the existing specification, design it explicitly and avoid storing redundant raw model output.

---

# 36. Downstream Interface

Expose a clean AI output interface.

Conceptually:

AI Processor
    ↓
AI Result

AI Result may contain:

- frame metadata
- detections
- tracks
- model metadata

The result must be independent of the underlying YOLO library.

---

# 37. Phase 5 Boundary

The output of Phase 4 must be suitable for Phase 5.

Phase 5 will consume tracked vehicle observations and perform:

- license plate detection
- OCR/ANPR
- plate normalization
- plate confidence
- plate-to-track association

Do not implement those now.

---

# 38. Testing

Create automated tests for:

## Frame Sampling

- correct inference rate
- sampling behavior
- timestamp preservation
- camera isolation

## Detector

- model loading
- confidence filtering
- class filtering
- bounding box conversion
- invalid model output

## Detection Schema

- validation
- serialization
- coordinate correctness
- metadata propagation

## Tracker

- new track
- continuing track
- missed detection
- lost track
- ended track
- multiple objects
- camera isolation
- stream-session isolation

## AI Failure

- model error
- invalid frame
- tracker error
- GPU failure where testable

## Performance

- inference latency
- throughput
- queue behavior
- dropped frames

Use mocks for most unit tests.

---

# 39. Real Model Test

Perform actual model inference using the configured model.

Verify:

- model loads
- frames are accepted
- detections are produced
- vehicle classes are recognized
- bounding boxes are valid
- normalized output is correct

Do not report model accuracy unless a proper evaluation dataset/test protocol is used.

---

# 40. Real Sentinel Integration Test

Use the Phase 3 real stream pipeline where possible.

Test multiple cameras.

Prefer:

- H.264 camera
- HEVC camera
- different resolution camera

Verify:

Sentinel
→ RTSP
→ FFmpeg
→ Frame
→ AI
→ Detection
→ Tracking

---

# 41. Performance Test

Measure at least:

1 camera

then:

3 cameras

where hardware permits.

Record:

- camera count
- stream FPS
- AI inference FPS
- inference latency
- detections
- active tracks
- CPU
- RAM
- GPU usage
- queue depth
- dropped frames

Do not extrapolate 50-camera performance from a 1-camera test.

---

# 42. Windows Compatibility

The development environment is Windows.

Ensure the AI stack can run in the documented Windows environment.

Support CPU execution for development.

CUDA support may be used when available.

Do not make Linux-specific assumptions.

---

# 43. Docker Boundary

Do not force the complete AI stack into Docker during this phase unless the existing project architecture explicitly requires it.

AI development may run natively on Windows while PostgreSQL/infrastructure remains containerized.

If Docker is used for AI, document GPU/runtime requirements.

---

# 44. Implementation Process

## Step 1 — Inspect

Inspect Phase 1–3.

Verify:

- camera registry
- frame interface
- PTS handling
- stream sessions
- worker lifecycle
- queue behavior

---

## Step 2 — Design

Before implementation, define:

- AI processor
- detector interface
- model adapter
- frame sampler
- detection schema
- tracker
- track lifecycle
- AI metrics

---

## Step 3 — Implement Detector

Implement:

Frame
→ Detector
→ Normalized Detection

Test it independently.

---

## Step 4 — Implement Tracker

Implement:

Detection
→ Tracker
→ Track

Ensure camera/session isolation.

---

## Step 5 — Integrate

Connect:

Phase 3
→ AI Processor

Do not modify RTSP internals unnecessarily.

---

## Step 6 — Test

Run automated tests.

Fix actual failures.

---

## Step 7 — Real Model

Run actual model inference.

---

## Step 8 — Real Streams

Run AI on real Sentinel streams where possible.

---

## Step 9 — Measure

Collect actual performance metrics.

---

## Step 10 — Document

Update documentation with:

- model setup
- configuration
- supported classes
- device setup
- Windows instructions
- actual test results
- performance measurements

---

# 45. Definition of Done

Phase 4 is complete when:

- [ ] Phase 3 frames reach the AI layer.
- [ ] Frame sampling works.
- [ ] Sampling rate is configurable.
- [ ] YOLO-family detector is integrated behind an abstraction.
- [ ] Model loads successfully.
- [ ] CPU inference works.
- [ ] CUDA works where available.
- [ ] Vehicle classes are detected.
- [ ] Confidence filtering works.
- [ ] Bounding boxes are normalized.
- [ ] Original-frame coordinate mapping works.
- [ ] Detection metadata is preserved.
- [ ] PTS is preserved.
- [ ] Timestamp source is preserved.
- [ ] Object tracking works.
- [ ] Track lifecycle works.
- [ ] Track IDs are camera/session scoped.
- [ ] Cross-camera tracking is NOT implemented.
- [ ] AI failures do not terminate streaming.
- [ ] AI queues remain bounded.
- [ ] Dropped frames are measurable.
- [ ] Inference performance is measured.
- [ ] Multiple cameras can feed AI.
- [ ] Automated tests pass.
- [ ] Real model inference is verified.
- [ ] Real Sentinel stream inference is tested where possible.
- [ ] No ANPR/OCR functionality has been implemented.

---

# 46. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show the actual:

Phase 3
→ Frame Sampler
→ Detector
→ Normalizer
→ Tracker
→ AI Result

architecture.

## Files Created/Modified

## Model

Report:

- model
- version
- device
- input size
- configuration

## Detection Results

Report actual test results.

## Tracking Results

Report:

- number of tracks
- track lifecycle behavior
- camera/session isolation

## Real Camera Tests

For each tested camera:

- camera ID
- codec
- resolution
- stream FPS
- AI FPS
- detections
- active tracks
- errors

## Performance

Report actual:

- inference latency
- AI FPS
- CPU
- RAM
- GPU
- queue depth
- dropped frames

## Tests

Report every test actually executed.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 5 — ANPR / License Plate Recognition**

Do not implement Phase 5 automatically.