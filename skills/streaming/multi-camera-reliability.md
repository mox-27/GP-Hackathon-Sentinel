# Multi-Camera Reliability Skill

## Purpose

Ensure the streaming subsystem remains operational when individual cameras fail.

---

## Failure Isolation

Failures must remain scoped to the affected camera.

Example:

Camera 6:
OFFLINE

Camera 13:
RUNNING

Camera 26:
RUNNING

The manager should remain operational.

---

## Failure Categories

Distinguish:

- network failure
- RTSP failure
- decoder failure
- inactivity
- malformed stream
- resource exhaustion
- application shutdown

---

## Health

Per-camera health should include:

- camera_id
- state
- last_frame_time
- last_successful_connection
- reconnect_count
- current stream_session_id
- last_error

---

## Aggregate Health

The manager should be able to determine:

ALL_HEALTHY
DEGRADED
ALL_FAILED
STOPPING
STOPPED

Do not mark the entire system unhealthy because one camera is offline.

---

## Recovery

A failed worker should be recoverable without restarting unrelated workers.

---

## Circuit Protection

If a camera repeatedly fails, avoid aggressive reconnect loops.

Use:

- bounded retries
- exponential/backoff delay
- failure counters

The exact policy should be configurable.

---

## Observability

Record transitions such as:

CONNECTED
→ DISCONNECTED
→ RECONNECTING
→ CONNECTED

These transitions are valuable for operational diagnostics.

---

## Testing

Simulate:

- one camera failure
- multiple camera failures
- repeated reconnect
- decoder crash
- frame inactivity
- manager shutdown
- recovery after failure