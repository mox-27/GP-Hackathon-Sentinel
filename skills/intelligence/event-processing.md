# Event Processing Skill

## Purpose

Convert low-level AI/ANPR observations into normalized intelligence events.

---

## Input

Possible inputs:

- vehicle detection
- vehicle track
- plate observation
- ANPR result
- camera metadata
- timestamps

---

## Processing

Observation
    ↓
Validation
    ↓
Normalization
    ↓
Deduplication
    ↓
Correlation
    ↓
Event

---

## Event Types

Initial event types may include:

VEHICLE_OBSERVED
PLATE_RECOGNIZED
VEHICLE_MOVEMENT
CAMERA_TRANSITION
REPEATED_OBSERVATION

Do not create unsupported event types unnecessarily.

---

## Event Identity

Every event requires a unique event ID.

Do not use:

- plate number
- track ID
- camera ID

as the event ID.

---

## Event Timestamp

Use the source observation timestamp whenever available.

Do not use API request time as the event timestamp.

---

## Event Source

Every event should identify its source.

Example:

source:

ANPR

or:

TRACKING

---

## Camera

Retain:

camera_id

and:

camera location

where appropriate.

---

## Confidence

Do not discard upstream confidence values.

Retain relevant:

- detection confidence
- plate confidence
- OCR confidence
- association confidence

---

## Event Immutability

Once a historical event has been persisted, avoid silently changing its factual content.

Corrections should be explicit.

---

## Phase Boundary

This skill handles event generation.

It does not implement:

- UI
- watchlist management
- police alerts
- case management