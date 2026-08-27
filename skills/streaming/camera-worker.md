# Camera Worker Skill

## Purpose

Define the lifecycle of one individual CCTV camera worker.

---

## Responsibility

A Camera Worker manages exactly one camera.

Conceptually:

Camera Worker
    ↓
Stream Decoder
    ↓
Frame Queue

---

## Worker State

Recommended states:

CREATED
STARTING
CONNECTING
RUNNING
RECONNECTING
FAILED
STOPPING
STOPPED

---

## Lifecycle

STARTING
   ↓
CONNECTING
   ↓
RUNNING
   ↓
RECONNECTING
   ↓
RUNNING

Permanent/unrecoverable failure:

RUNNING
   ↓
FAILED

Shutdown:

RUNNING
   ↓
STOPPING
   ↓
STOPPED

---

## Camera Identity

Worker identity is based on:

camera_id

Do not identify workers using:

- camera name
- RTSP URL
- camera number

---

## Stream Session

A new connection/reconnection should create appropriate stream-session state.

Do not assume a reconnect belongs to the same stream session.

---

## Responsibilities

Worker should:

- obtain RTSP configuration
- start decoder
- consume decoded frames
- publish frames
- monitor decoder health
- detect inactivity
- trigger reconnect
- stop cleanly

---

## Error Isolation

An exception inside one worker must not terminate the Stream Manager.

Catch expected worker-level failures and report them.

Unexpected failures should transition the worker to an appropriate state and be logged.

---

## Reconnection

Use controlled backoff.

Do not reconnect continuously in a tight loop.

---

## Shutdown

Use cooperative cancellation.

Do not abruptly terminate resources unless graceful shutdown fails.

---

## Memory

Do not store unlimited frame history.

The worker should publish frames and release references that are no longer needed.

---

## Metrics

Track:

- worker uptime
- frames received
- frames published
- reconnect count
- current FPS
- last frame time
- last error
- current state
- current stream session

---

## No AI

The worker must not contain AI inference logic.