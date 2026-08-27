# Stream Manager Skill

## Purpose

Manage the lifecycle of multiple Sentinel CCTV streams concurrently.

The Stream Manager is responsible for orchestration, not video decoding.

---

## Architecture

Camera Registry
    ↓
Stream Manager
    ↓
Camera Workers
    ↓
Phase 2 Stream/Decoder Interface
    ↓
Frame Queues
    ↓
Downstream Consumers

---

## Responsibilities

The Stream Manager must:

- discover enabled cameras from the camera registry
- start camera workers
- stop camera workers
- restart failed workers
- track worker state
- expose aggregate stream health
- coordinate graceful shutdown

---

## Separation of Responsibilities

Stream Manager:

- orchestration
- lifecycle
- worker management

Camera Worker:

- individual camera lifecycle

Stream Decoder:

- RTSP
- FFmpeg
- decoding

Frame Queue:

- bounded buffering
- backpressure behavior

Do not combine all responsibilities into one class.

---

## Camera Isolation

Every camera must have independent state.

Failure of:

Camera 6

must not terminate:

Camera 13
Camera 26

---

## Worker Identity

A worker must be associated with:

- camera_id
- worker_id
- current stream_session_id

Do not use camera name as identity.

---

## Startup

When the manager starts:

1. load cameras
2. determine enabled cameras
3. create workers
4. start workers
5. monitor worker state

Do not block application startup indefinitely waiting for every camera to connect.

---

## Shutdown

When shutting down:

1. stop accepting new workers
2. signal workers to stop
3. stop decoders
4. close queues/resources
5. wait for worker termination
6. report remaining failures

Shutdown must be bounded.

---

## Dynamic Camera Changes

The architecture should permit future camera registry synchronization.

Do not require application restart merely because a camera is added or removed.

However, dynamic synchronization does not need to be fully implemented unless required by the Phase 3 specification.

---

## State

Track aggregate states such as:

STARTING
RUNNING
DEGRADED
STOPPING
STOPPED

A manager may be DEGRADED when some cameras are unavailable but the manager itself remains operational.

---

## No AI

The Stream Manager produces frames.

It does not:

- run YOLO
- detect objects
- track vehicles
- perform ANPR