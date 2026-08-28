# Observability Skill

## Purpose

Make the platform diagnosable during operation.

---

## Metrics

Collect:

### Streaming

- active cameras
- online cameras
- reconnects
- FPS
- dropped frames

### AI

- inference FPS
- latency
- detections
- active tracks
- model errors

### ANPR

- plate detections
- OCR attempts
- OCR success
- OCR latency
- low-confidence results

### Events

- observations
- events
- correlations
- duplicates

### API

- request count
- latency
- errors

### Database

- query latency
- connections
- errors

---

## Logs

Use structured logs.

Include:

- timestamp
- level
- service
- camera_id where applicable
- stream_session_id where applicable
- request ID where applicable
- error

---

## Log Levels

Support:

DEBUG
INFO
WARNING
ERROR

Do not log sensitive credentials.

---

## Correlation

Where practical, use request/event IDs to trace operations.

---

## Metrics

Do not rely only on logs for quantitative monitoring.