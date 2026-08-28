# System Validation Skill

## Purpose

Validate that all phases work together.

---

# Validation Categories

## Functional

Verify every major feature.

## Performance

Verify measured throughput and latency.

## Security

Verify authentication and authorization.

## Reliability

Verify recovery after failures.

## Deployment

Verify clean installation/startup.

---

# Functional Checklist

- camera discovery
- RTSP ingestion
- multi-camera streaming
- vehicle detection
- tracking
- ANPR
- event processing
- cross-camera correlation
- search
- timeline
- watchlists
- alerts
- dashboard

---

# Data Integrity

Verify:

camera_id
stream_session_id
track_id
observation_id
event_id
alert_id

remain correctly related.

---

# Timestamp Integrity

Verify source timestamps survive:

stream
→
AI
→
ANPR
→
event
→
search
→
dashboard

---

# Error Integrity

Verify errors do not become fake successful results.

---

# Regression

Run the complete test suite after integration.
