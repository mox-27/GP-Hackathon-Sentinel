# Event Schema Skill

## Purpose

Define a stable event contract for the intelligence layer.

---

## Event

An event should contain:

- event_id
- event_type
- camera_id
- stream_session_id
- track_id where available
- timestamp
- source
- confidence information
- event payload
- created_at

---

## Example

{
    "event_id": "...",
    "event_type": "PLATE_RECOGNIZED",
    "camera_id": "6",
    "stream_session_id": "...",
    "track_id": 42,
    "timestamp": "...",
    "source": "ANPR",
    "payload": {
        "plate": "GJ01AB1234"
    }
}

---

## Payload

Payload contents depend on event type.

Do not create one enormous universal schema containing every possible field.

---

## Versioning

Event schemas should be versionable.

Example:

schema_version = 1

Future changes must not silently break consumers.

---

## IDs

Keep separate:

event_id
camera_id
track_id
observation_id
plate number

---

## Serialization

Events must be serializable independently of:

- OpenCV
- FFmpeg
- YOLO
- OCR library

---

## Historical Data

Persist enough information to reconstruct what happened.

Do not persist raw model internals unnecessarily.