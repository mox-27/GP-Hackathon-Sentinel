# End-to-End Integration Skill

## Purpose

Validate the complete Sentinel platform from camera input to investigation output.

---

## Complete Pipeline

Camera
 ↓
RTSP
 ↓
Stream Manager
 ↓
Frame Sampling
 ↓
Vehicle Detection
 ↓
Tracking
 ↓
Plate Detection
 ↓
OCR
 ↓
ANPR Observation
 ↓
Event Processing
 ↓
Correlation
 ↓
Search / Watchlist
 ↓
Alert
 ↓
Dashboard
 ↓
Investigation

---

## Principle

Every stage must communicate through defined interfaces.

Do not bypass intermediate services merely for the demo.

---

## Traceability

A final alert should be traceable to:

Alert
 ↓
Event
 ↓
ANPR Observation
 ↓
Track
 ↓
Frame
 ↓
Camera

---

## Integration Test

Verify the complete chain using deterministic test data.

---

## Failure

A failure in one subsystem should produce a controlled error.

It must not silently generate false intelligence.

---

## Logging

Use correlation/request/event IDs where available.

---

## Final Validation

Verify:

- data flows correctly
- timestamps remain correct
- camera identity remains correct
- confidence values remain intact
- IDs remain consistent
- no duplicated events are created unnecessarily