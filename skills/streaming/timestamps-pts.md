# Video Timestamp and PTS Skill

## Purpose

Preserve temporal information from the CCTV stream.

This is critical for later vehicle movement reconstruction.

---

## Primary Rule

Do not use frame arrival time as the primary event timestamp.

Prefer the timestamp information associated with the video stream.

---

## PTS

Preserve:

- PTS
- time base
- derived presentation timestamp where possible

The conversion must account for the stream time base.

Conceptually:

timestamp = PTS × time_base

Do not assume:

PTS = milliseconds

---

## Arrival Time

The system may record frame arrival time for diagnostics.

However:

arrival_time

is not equivalent to:

source_video_time

---

## Timestamp Sources

Keep track of the timestamp source.

For example:

STREAM_PTS
STREAM_TIMESTAMP
FALLBACK_ARRIVAL_TIME

If fallback is required, explicitly mark it.

---

## Monotonicity

Monitor timestamp progression.

Expected behavior:

PTS1 < PTS2 < PTS3

Timestamp discontinuities should be detected.

---

## Discontinuity

Possible causes:

- camera restart
- RTSP reconnect
- encoder restart
- VMS restart
- stream reset

When a new stream session begins, tracking/timestamp state should be reset appropriately.

---

## Stream Session

Each connection/reconnection lifecycle should have a stream session identifier.

Conceptually:

camera_id
+
stream_session_id
+
PTS

provides a strong temporal context.

---

## Testing

Test:

- increasing PTS
- rational time bases
- timestamp gaps
- timestamp reset
- reconnect
- missing PTS
- fallback timestamp