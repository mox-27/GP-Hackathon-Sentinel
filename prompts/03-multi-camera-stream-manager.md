# Phase 3 — Multi-Camera Stream Manager

## Role

You are the senior video-streaming/platform engineer implementing Phase 3 of the Sentinel Gujarat Police CCTV Intelligence Platform.

Before implementation, read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/03-multi-camera-stream-manager.md

Read the relevant skills:

- skills/architecture/system-architecture.md
- skills/architecture/service-boundaries.md
- skills/backend/fastapi.md
- skills/backend/error-handling.md
- skills/database/postgresql.md
- skills/database/migrations.md
- skills/devops/environment-config.md
- skills/testing/testing-strategy.md

Streaming skills:

- skills/streaming/rtsp.md
- skills/streaming/ffmpeg.md
- skills/streaming/stream-probing.md
- skills/streaming/frame-decoding.md
- skills/streaming/timestamps-pts.md
- skills/streaming/stream-reliability.md
- skills/streaming/stream-manager.md
- skills/streaming/camera-worker.md
- skills/streaming/frame-queue.md
- skills/streaming/backpressure.md
- skills/streaming/resource-management.md
- skills/streaming/multi-camera-reliability.md

First inspect the existing Phase 1 and Phase 2 implementation.

Do not overwrite working components without understanding them.

---

# 1. Objective

Extend the Phase 2 single-stream capability into a reliable multi-camera stream-management system.

The target architecture is:

Camera Registry
        ↓
Stream Manager
        ↓
┌───────┼────────┐
↓       ↓        ↓
Worker  Worker   Worker
Cam 6   Cam 13   Cam 26
↓       ↓        ↓
Decoder Decoder  Decoder
↓       ↓        ↓
Queue   Queue    Queue
└───────┼────────┘
        ↓
Downstream Frame Interface
        ↓
Phase 4 AI

---

# 2. Critical Scope Boundary

Implement:

- multi-camera worker management
- worker lifecycle
- camera isolation
- bounded frame queues
- backpressure
- frame dropping policy
- resource management
- aggregate health
- per-camera health
- graceful startup
- graceful shutdown
- reconnect coordination
- operational metrics

Do NOT implement:

- YOLO
- object detection
- tracking
- ANPR
- OCR
- watchlists
- alerts
- GIS
- cross-camera correlation
- vehicle identity
- Kafka
- Redis
- Kubernetes

---

# 3. Reuse Phase 2

Do not duplicate the Phase 2 RTSP/FFmpeg implementation.

Reuse the existing interfaces for:

- RTSP connection
- FFmpeg
- stream probing
- decoding
- PTS
- frame representation

Phase 3 should orchestrate those components.

---

# 4. Stream Manager

Create a Stream Manager responsible for:

- loading camera configuration
- starting workers
- stopping workers
- restarting failed workers
- tracking workers
- aggregate health
- graceful shutdown

Do not make the Stream Manager responsible for decoding video.

---

# 5. Camera Worker

Create one worker per active camera.

Each worker manages:

- one camera
- one stream lifecycle
- one stream session at a time
- one frame output queue

Worker failures must remain isolated.

---

# 6. Camera Identity

Use the database camera ID.

Do not use:

- name
- number
- location
- RTSP URL

for worker identity.

---

# 7. Worker Lifecycle

Implement a clear state machine.

Recommended:

CREATED
→ STARTING
→ CONNECTING
→ RUNNING
→ RECONNECTING
→ RUNNING

Shutdown:

RUNNING
→ STOPPING
→ STOPPED

Unrecoverable failure:

RUNNING
→ FAILED

State transitions must be observable.

---

# 8. Multi-Camera Startup

The system must be able to start multiple cameras concurrently.

Do not connect cameras sequentially if that would unnecessarily block startup.

However, do not create unlimited simultaneous startup operations.

Use controlled concurrency.

---

# 9. Maximum Workers

Provide configurable worker limits.

Example:

MAX_STREAM_WORKERS

The exact default must be appropriate for local development and documented.

Do not assume the development machine can decode all available cameras simultaneously.

---

# 10. Camera Selection

Use the Phase 1 camera registry.

Do not hard-code:

Camera 6
Camera 13
Camera 26

into application logic.

These cameras are only useful for integration testing.

---

# 11. Frame Queue

Every camera must have an independent bounded queue.

Conceptually:

Camera 6
    ↓
Queue 6

Camera 13
    ↓
Queue 13

Camera 26
    ↓
Queue 26

A slow consumer for Camera 6 must not block Camera 13.

---

# 12. Queue Capacity

Do not use an unlimited queue.

Make queue capacity configurable.

Document the chosen development default.

---

# 13. Frame Dropping

If a queue is full, implement a documented real-time strategy.

Prefer freshness over accumulating stale frames.

Possible strategy:

drop oldest

or:

keep latest

Choose one deliberately and test it.

Do not silently drop frames without metrics.

---

# 14. Backpressure

Measure:

producer FPS
consumer FPS
queue depth
latency

If:

producer FPS > consumer FPS

the queue must remain bounded.

Do not solve the problem by continuously increasing queue size.

---

# 15. Frame Metadata

Every frame delivered downstream must preserve:

- camera_id
- stream_session_id
- PTS
- timestamp
- timestamp source
- width
- height
- pixel format
- frame number where applicable

Phase 3 must not strip metadata.

---

# 16. Timestamp Integrity

Do not replace Phase 2 PTS handling.

Preserve:

- original PTS
- time base-derived timestamp
- timestamp source

Do not use frame arrival time as the primary source timestamp.

---

# 17. Stream Sessions

Each camera connection lifecycle must have appropriate stream-session state.

Example:

Camera 6
Session A
→ disconnect
→ Session B

Do not merge sessions accidentally.

---

# 18. Reconnection

Workers must recover from:

- network failures
- FFmpeg failures
- decoder failures
- inactivity
- stream disconnects

Recovery sequence:

1. mark worker unhealthy
2. record failure
3. clean up failed resources
4. wait using backoff
5. create/reinitialize stream session
6. reconnect
7. resume frame delivery

---

# 19. Reconnect Backoff

Do not reconnect in a tight loop.

Use bounded backoff.

Repeated failures must not cause:

- CPU exhaustion
- network flooding
- FFmpeg process explosion

---

# 20. Failure Isolation Test

Explicitly test:

Camera 6 fails.

Expected:

Camera 6
→ RECONNECTING/FAILED

Camera 13
→ RUNNING

Camera 26
→ RUNNING

Stream Manager
→ RUNNING/DEGRADED

The entire application must not terminate.

---

# 21. FFmpeg Process Management

Track child processes created for each camera.

When a worker stops:

- terminate FFmpeg
- wait for process exit
- release resources

Verify that no orphan FFmpeg processes remain.

---

# 22. Resource Management

Track at least:

- active workers
- FFmpeg processes
- queue sizes
- decoded FPS
- dropped frames
- reconnect count

Where possible, measure:

- CPU
- memory

Do not add external monitoring infrastructure yet.

---

# 23. Aggregate Health

Provide a mechanism to determine overall stream manager health.

Example:

ALL_HEALTHY

or:

DEGRADED

or:

ALL_FAILED

A single offline camera must not automatically mark the complete system as unavailable.

---

# 24. Per-Camera Health

Track:

- camera_id
- state
- last frame
- last connection
- reconnect count
- current stream session
- runtime codec
- resolution
- FPS
- last error

Use the existing Phase 2 runtime metadata.

---

# 25. API

If the existing architecture supports operational APIs, expose a lightweight stream-health endpoint.

For example:

GET /api/streams/status

Possible conceptual response:

{
    "status": "degraded",
    "cameras": [
        {
            "camera_id": "6",
            "state": "running",
            "fps": 24.8
        },
        {
            "camera_id": "13",
            "state": "reconnecting"
        }
    ]
}

Use actual project API conventions.

Do not build the final dashboard.

---

# 26. No Video Proxy

Do not implement:

- WebRTC server
- HLS server
- browser video proxy
- live video dashboard

Phase 3 is an internal stream-management layer.

---

# 27. Downstream Frame Interface

Expose a stable interface that Phase 4 can consume.

Conceptually:

Stream Manager
    ↓
Camera Worker
    ↓
Frame Queue
    ↓
Frame Consumer Interface

The AI layer must not need to know:

- FFmpeg command lines
- RTSP protocol details
- worker internals

---

# 28. AI Boundary

Phase 4 will consume frames from Phase 3.

Do not implement any AI inference now.

Do not import:

- PyTorch
- Ultralytics
- YOLO

unless an existing project dependency requires them for unrelated reasons.

---

# 29. Testing

Create automated tests for:

## Stream Manager

- start workers
- stop workers
- worker tracking
- worker limits
- aggregate state

## Camera Worker

- startup
- successful connection
- decoder failure
- reconnect
- shutdown
- state transitions

## Queue

- enqueue
- dequeue
- full queue
- frame dropping
- shutdown

## Backpressure

- producer faster than consumer
- queue remains bounded
- dropped frames counted
- latency behavior

## Failure Isolation

- one worker fails
- other workers continue

## Resource Management

- FFmpeg cleanup
- worker cleanup
- no orphan processes where testable

---

# 30. Integration Testing

Use actual Sentinel cameras where available.

Prefer testing multiple cameras simultaneously.

At minimum attempt:

- one H.264 camera
- one HEVC camera
- one different-resolution camera

Useful candidates from the current Sentinel camera metadata include:

Camera 6
Camera 13
Camera 26

Do not assume these streams are currently available.

Verify actual availability before reporting success.

---

# 31. Multi-Camera Test

Run several streams simultaneously for a meaningful test period.

Record:

- number of cameras
- runtime FPS per camera
- total decoded FPS
- queue depth
- dropped frames
- reconnects
- CPU
- memory
- errors

Do not claim scalability without measured results.

---

# 32. Stress Testing

Start with:

1 camera
→ 3 cameras
→ 5 cameras

If hardware permits, continue to:

10 cameras
→ 20 cameras
→ more

Do not attempt 50+ cameras merely for a checkbox.

The available hardware determines meaningful local limits.

---

# 33. Performance Goal

The objective is not maximum FPS.

The objective is:

- stable streams
- bounded memory
- controlled latency
- isolated failures
- predictable resource usage

A lower but stable processing rate is preferable to uncontrolled buffering.

---

# 34. Graceful Shutdown

When the application stops:

1. stop new worker creation
2. signal all workers
3. stop frame production
4. close queues
5. terminate decoders
6. wait for workers
7. release resources
8. exit cleanly

Shutdown must not leave:

- FFmpeg processes
- active RTSP connections
- blocked worker threads/tasks

behind.

---

# 35. Windows Compatibility

The development environment is Windows.

Do not require:

- systemd
- Linux-only process managers
- Linux-only filesystem paths

FFmpeg must work in the documented Windows development environment.

---

# 36. Implementation Process

## Step 1 — Inspect

Inspect the Phase 1 and Phase 2 implementation.

Verify:

- camera registry
- RTSP interface
- decoder interface
- frame representation
- timestamp handling

---

## Step 2 — Design

Before implementation, describe:

- Stream Manager
- Camera Worker
- queue architecture
- backpressure strategy
- lifecycle
- health model

---

## Step 3 — Implement

Implement only Phase 3.

Do not refactor unrelated components unless required for integration.

---

## Step 4 — Automated Tests

Run the complete relevant test suite.

Fix actual failures.

---

## Step 5 — Multi-Camera Integration

Run multiple Sentinel streams simultaneously where possible.

---

## Step 6 — Failure Testing

Intentionally interrupt at least one stream where safely possible.

Verify that unrelated cameras remain operational.

---

## Step 7 — Shutdown Testing

Start multiple streams and terminate the application.

Verify clean shutdown and FFmpeg cleanup.

---

# 37. Definition of Done

Phase 3 is complete when:

- [ ] Stream Manager exists.
- [ ] Camera Worker exists.
- [ ] Multiple cameras can run concurrently.
- [ ] Workers are independently managed.
- [ ] Camera IDs come from the registry.
- [ ] No camera IDs/URLs are hard-coded.
- [ ] Each camera has bounded buffering.
- [ ] Backpressure is handled.
- [ ] Frame-dropping strategy is documented.
- [ ] Dropped frames are measurable.
- [ ] Frame metadata is preserved.
- [ ] PTS/timestamps remain intact.
- [ ] Stream sessions are maintained.
- [ ] Reconnection works.
- [ ] Reconnection uses controlled backoff.
- [ ] One camera failure does not terminate other cameras.
- [ ] FFmpeg processes are cleaned up.
- [ ] Aggregate stream health is available.
- [ ] Per-camera health is available.
- [ ] Graceful shutdown works.
- [ ] Automated tests pass.
- [ ] Multiple real Sentinel streams have been tested where possible.
- [ ] Resource usage has been measured.
- [ ] No AI functionality has been implemented.

---

# 38. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show the actual implemented architecture.

## Files Created/Modified

## Worker Configuration

Report:

- maximum workers
- queue size
- retry/backoff settings

## Camera Test Results

For each tested camera report:

- camera ID
- codec
- resolution
- FPS
- stream state
- decoded frames
- dropped frames
- reconnects

## Multi-Camera Results

Report:

- number of simultaneous cameras
- total FPS
- per-camera FPS
- CPU
- memory
- queue behavior

## Failure Isolation

Describe the actual failure test and result.

## Shutdown

Report whether FFmpeg processes/resources were cleaned up.

## Automated Tests

Report actual test results.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 4 — AI Detection & Object Tracking**

Do not implement Phase 4 automatically.