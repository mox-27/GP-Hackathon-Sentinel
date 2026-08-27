# Phase 2 — RTSP Ingestion & Frame Decoding

## Role

You are the senior video-streaming engineer implementing Phase 2 of the Sentinel Gujarat Police CCTV Intelligence Platform.

Read the following before making changes:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/02-rtsp-ingestion.md

Relevant skills:

- skills/architecture/system-architecture.md
- skills/architecture/service-boundaries.md
- skills/backend/fastapi.md
- skills/backend/error-handling.md
- skills/database/postgresql.md
- skills/database/migrations.md
- skills/devops/environment-config.md
- skills/testing/testing-strategy.md
- skills/streaming/rtsp.md
- skills/streaming/ffmpeg.md
- skills/streaming/stream-probing.md
- skills/streaming/frame-decoding.md
- skills/streaming/timestamps-pts.md
- skills/streaming/stream-reliability.md

First inspect the existing repository and Phase 1 implementation.

Do not blindly overwrite existing code.

---

# 1. Objective

Implement reliable RTSP ingestion from the camera registry created in Phase 1.

The target flow is:

Camera Registry
    ↓
Camera RTSP URL
    ↓
RTSP over TCP
    ↓
FFmpeg
    ↓
Runtime Stream Probe
    ↓
Decoder
    ↓
Decoded Frame
    ↓
Frame Metadata
    ↓
Downstream Frame Interface

The final output of this phase is a reliable decoded-frame interface.

---

# 2. Critical Scope Boundary

This phase implements:

- RTSP connectivity
- FFmpeg integration
- stream probing
- video decoding
- frame extraction
- frame metadata
- PTS/timestamp preservation
- stream sessions
- basic reconnect behavior
- stream health

This phase MUST NOT implement:

- YOLO
- object detection
- object tracking
- ANPR
- OCR
- watchlists
- alerts
- GIS
- cross-camera vehicle correlation
- dashboard
- Kafka
- Redis
- RabbitMQ
- Kubernetes

---

# 3. Camera Source

Use cameras from the Phase 1 database registry.

Do not hard-code:

- camera IDs
- RTSP URLs
- codec
- resolution
- FPS

The camera registry is the source of the RTSP URL.

---

# 4. Test Cameras

Use real Sentinel cameras for integration testing where available.

Prefer cameras representing different stream characteristics.

Examples from the supplied Sentinel data include:

Camera 6:
- HEVC
- 1920×1080
- 25 FPS

Camera 13:
- H.264
- 1920×1080
- 12.5 FPS

Camera 26:
- HEVC
- 2560×1440
- approximately 13 FPS

These are declared metadata values.

Runtime probing must determine actual stream properties.

---

# 5. RTSP Transport

Use:

RTSP over TCP

Do not default to UDP.

The implementation should expose transport configuration where appropriate.

---

# 6. FFmpeg

Use FFmpeg as the initial media-processing foundation.

FFmpeg should handle:

- RTSP connection
- demuxing
- decoding
- codec handling
- stream probing
- frame extraction

Do not implement a second media framework unless the existing repository already requires it.

Do not introduce GStreamer in this phase unless a concrete technical requirement is demonstrated.

---

# 7. Runtime Stream Probe

After connecting, determine actual stream properties where possible.

Record:

- codec
- width
- height
- FPS
- pixel format
- time base
- video stream index
- bitrate if available

Compare runtime information with Sentinel-declared metadata where useful for diagnostics.

Do not overwrite Sentinel-declared metadata simply because runtime values differ.

---

# 8. Stream Session

Every stream connection lifecycle should have a stream session identifier.

Example:

Camera 6
    ↓
Session A
    ↓
Disconnect
    ↓
Session B

Session B must not blindly inherit all state from Session A.

A stream session should have:

- session_id
- camera_id
- start_time
- end_time
- connection status
- reconnect information
- runtime metadata

Use an appropriate persistence strategy consistent with the existing architecture.

Do not overbuild the schema.

---

# 9. Decoded Frame

Create a clear internal frame representation.

It should retain at least:

- frame data
- camera_id
- stream_session_id
- PTS
- timestamp
- timestamp source
- width
- height
- pixel format
- optional local frame number

Example conceptual object:

Frame
{
    camera_id,
    stream_session_id,
    data,
    pts,
    timestamp,
    timestamp_source,
    width,
    height,
    pixel_format,
    frame_number
}

Follow existing project conventions rather than copying this literally.

---

# 10. Timestamp Handling

Preserve source video timestamps.

Do not use:

datetime.now()

as the primary timestamp.

Use PTS and stream time base where available.

Record arrival time separately if useful for diagnostics.

If source timestamps are unavailable:

1. use the documented fallback
2. mark the timestamp source
3. log/measure the condition

Never silently pretend an arrival timestamp is a source timestamp.

---

# 11. Timestamp Conversion

Do not assume PTS is milliseconds.

Use the stream time base.

Conceptually:

timestamp_seconds = pts × time_base

Preserve the original PTS as well as the derived timestamp.

---

# 12. Frame Validation

Reject or safely skip:

- null frames
- empty frames
- invalid dimensions
- malformed decoded data

Do not terminate the stream worker because of one invalid frame.

---

# 13. Frame Delivery

Create a clean interface for downstream consumers.

For example:

StreamDecoder
    ↓
Frame

The downstream AI system should later be able to consume frames without knowing FFmpeg implementation details.

Do not expose raw FFmpeg internals as the project's domain API.

---

# 14. Memory Management

Do not create an unlimited frame buffer.

Use a bounded queue/interface where buffering is required.

If the downstream consumer becomes slower than decoding, the design must eventually support backpressure/frame-dropping decisions.

Do not implement an enormous queue as a workaround.

---

# 15. Connection Timeout

RTSP connections must have finite timeout behavior.

Do not allow a dead camera to block forever.

The exact timeout should be configurable.

---

# 16. Reconnection

Implement basic controlled reconnection.

When a stream fails:

1. mark stream unhealthy
2. record the error
3. close the failed FFmpeg process/resources
4. wait using backoff
5. create a new stream session
6. reconnect
7. resume decoding if successful

Do not spin in a tight reconnect loop.

---

# 17. Failure Isolation

This is mandatory.

A failure in:

Camera 6

must NOT terminate:

Camera 13
Camera 26

If Phase 3 has not yet introduced the multi-camera manager, keep the implementation boundary ready for independent camera workers.

Do not prematurely build the complete multi-camera orchestration system.

---

# 18. Stream Health

Expose enough information to determine:

- connected/disconnected
- last frame timestamp
- last error
- reconnect count
- runtime codec
- runtime resolution
- runtime FPS
- stream session ID

A health representation may conceptually include:

{
    "camera_id": "6",
    "status": "connected",
    "last_frame": "...",
    "runtime_codec": "hevc",
    "width": 1920,
    "height": 1080,
    "fps": 25.0
}

Follow the existing API conventions.

---

# 19. Logging

Log:

- connection attempt
- connection success
- runtime stream properties
- stream session creation
- FFmpeg exit
- reconnect
- decode errors
- timestamp discontinuity
- prolonged frame inactivity

Always associate logs with:

- camera_id
- stream_session_id

Never log credentials.

Redact credentials from RTSP URLs.

---

# 20. Metrics

Collect basic metrics:

- frames received
- frames decoded
- decode FPS
- stream uptime
- reconnect count
- last frame time
- errors
- timestamp discontinuities

Do not introduce Prometheus/Grafana yet unless already present.

Simple internal metrics/logging are sufficient for Phase 2.

---

# 21. API

Only expose stream information through APIs if needed for verification or the existing architecture.

Do not build the live-camera dashboard yet.

A lightweight status endpoint is acceptable if useful.

Do not create a large API surface unnecessarily.

---

# 22. Real Sentinel Verification

Perform actual integration tests against Sentinel streams if the environment permits.

At minimum attempt:

Camera 6
Camera 13
Camera 26

For each successful stream, record:

- camera ID
- connection result
- runtime codec
- runtime resolution
- runtime FPS
- number of frames decoded
- test duration
- timestamp/PTS availability
- reconnect behavior if tested

Do not claim success without actually testing.

---

# 23. Different Stream Types

At minimum validate:

### H.264

Camera 13 is a useful test candidate.

### HEVC

Camera 6 and/or Camera 26 are useful candidates.

### Different resolutions

Validate both:

1920×1080

and:

2560×1440

where streams are available.

---

# 24. Runtime Metadata vs Sentinel Metadata

Example:

Sentinel says:

codec = hevc
width = 1920
height = 1080
fps = 25

Runtime probe says:

codec = hevc
width = 1920
height = 1080
fps = 25

Record the successful agreement.

If they differ:

do not silently change the Sentinel record.

Record the discrepancy for diagnostics.

---

# 25. No AI

Do not load or execute:

- YOLO
- PyTorch inference
- object detection
- tracking

The output is only:

decoded frames + metadata.

---

# 26. Testing

Create automated tests for:

## RTSP

- connection configuration
- timeout handling
- invalid URL handling
- connection failure handling

## FFmpeg

- command/configuration construction
- process startup failure
- process exit
- stderr handling

## Probing

- H.264
- HEVC
- missing metadata
- rational FPS
- resolution

## Frames

- valid frame
- invalid frame
- metadata propagation
- PTS propagation

## Sessions

- session creation
- session termination
- reconnect creates new session

## Reliability

- reconnect
- backoff
- failure isolation
- graceful shutdown

Use mocks for most automated tests.

Use real Sentinel streams for integration testing.

---

# 27. Performance Testing

Do not optimize heavily yet.

Establish a baseline.

Measure:

- input FPS
- decoded FPS
- CPU
- memory
- latency between frame PTS and processing
- frame drops if applicable

Record the hardware and software environment.

---

# 28. Windows Development

The implementation must remain compatible with the project's Windows development environment.

Do not require Linux-specific service managers.

FFmpeg should be discoverable/configurable through the development environment.

Docker may continue to provide PostgreSQL/PostGIS.

Do not move the entire video pipeline into Docker unless there is a demonstrated reason.

---

# 29. Implementation Process

Follow this sequence exactly.

## Step 1 — Inspect

Inspect:

- Phase 1 camera registry
- database schema
- backend architecture
- configuration
- existing dependencies
- existing tests

---

## Step 2 — Verify Camera Data

Confirm that Phase 1 can provide valid camera records and RTSP URLs.

Do not duplicate camera discovery logic.

---

## Step 3 — Design

Provide a concise design for:

- RTSP connector
- FFmpeg adapter
- stream probe
- frame representation
- timestamp handling
- stream session
- health state
- reconnect mechanism

---

## Step 4 — Implement

Implement only Phase 2.

---

## Step 5 — Automated Tests

Run the complete relevant test suite.

Fix actual failures.

---

## Step 6 — Real Stream Tests

Connect to real Sentinel cameras where available.

Do not replace failed real-stream testing with fabricated success.

---

## Step 7 — Verify

Verify:

Sentinel Camera Registry
        ↓
RTSP URL
        ↓
FFmpeg
        ↓
Decoded Frames
        ↓
PTS/timestamp
        ↓
Frame Interface

---

## Step 8 — Document

Update documentation with:

- FFmpeg requirements
- Windows setup
- configuration
- test commands
- actual stream verification results

---

# 30. Definition of Done

Phase 2 is complete only when:

- [ ] RTSP URLs come from the camera registry.
- [ ] RTSP uses TCP.
- [ ] FFmpeg integration works.
- [ ] H.264 is supported.
- [ ] HEVC is supported.
- [ ] Runtime stream probing works.
- [ ] Runtime resolution is captured.
- [ ] Runtime FPS is captured.
- [ ] Runtime codec is captured.
- [ ] Decoded frames are produced.
- [ ] Frame metadata is preserved.
- [ ] PTS is preserved.
- [ ] Stream time base is handled correctly.
- [ ] Timestamp source is tracked.
- [ ] Stream sessions exist.
- [ ] Reconnection creates appropriate new session state.
- [ ] Connection failures are handled.
- [ ] One stream failure does not terminate unrelated processing.
- [ ] FFmpeg processes/resources are cleaned up.
- [ ] Credentials are not leaked in logs.
- [ ] Automated tests pass.
- [ ] Real Sentinel streams have been tested where possible.
- [ ] No AI/ANPR functionality has been implemented.

---

# 31. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show:

Camera Registry
→ RTSP Connector
→ FFmpeg
→ Decoder
→ Frame Interface

## Files Created/Modified

## FFmpeg Configuration

## Stream Probe Results

Report actual results.

## Real Camera Tests

For each tested camera:

- camera ID
- result
- codec
- resolution
- FPS
- frames decoded
- timestamp/PTS status

## Reconnection Test

Report actual result.

## Automated Tests

Report actual tests and results.

## Performance

Report measured values.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 3 — Multi-Camera Stream Manager**

Do not implement Phase 3 automatically.