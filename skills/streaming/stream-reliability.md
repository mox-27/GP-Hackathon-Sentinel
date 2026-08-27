# Stream Reliability Skill

## Purpose

Ensure Sentinel streams remain operational despite temporary failures.

---

## Failure Types

Handle:

- connection timeout
- DNS/network failure
- RTSP server unavailable
- camera offline
- decoder failure
- FFmpeg process exit
- malformed packets
- timestamp discontinuity
- prolonged frame inactivity

---

## State Machine

Recommended:

STOPPED
   ↓
CONNECTING
   ↓
CONNECTED
   ↓
RECONNECTING
   ↓
CONNECTED

Failure:

CONNECTED
   ↓
ERROR
   ↓
RECONNECTING

---

## Reconnection

Use controlled retry with backoff.

Do not continuously reconnect in a tight loop.

---

## Backoff

The retry strategy should avoid:

100% CPU
+
network flooding
+
RTSP server overload

Use bounded backoff.

---

## Failure Isolation

Each camera must have independent connection state.

One failed camera must not terminate the entire ingestion process.

---

## Frame Inactivity

A connected process that stops receiving frames should eventually be considered unhealthy.

Use a configurable inactivity timeout.

---

## Graceful Shutdown

When the application shuts down:

1. stop accepting new work
2. terminate stream processing
3. terminate FFmpeg processes
4. release resources
5. close connections

---

## Observability

Track:

- connection state
- connection start
- last frame
- reconnect count
- last error
- decoded FPS
- stream session ID

---

## Phase 2 Boundary

Do not implement distributed stream orchestration.

That belongs to Phase 3.