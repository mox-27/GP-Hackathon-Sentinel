# ANPR Pipeline Skill

## Purpose

Define the complete license-plate recognition pipeline.

---

## Pipeline

Tracked Vehicle
    ↓
Plate Detection
    ↓
Plate Crop
    ↓
Image Preprocessing
    ↓
OCR
    ↓
Text Validation
    ↓
Plate Normalization
    ↓
Confidence Evaluation
    ↓
Track Association
    ↓
ANPR Observation

---

## Input

The primary input is a Phase 4 tracked vehicle.

It should contain:

- camera_id
- stream_session_id
- track_id
- vehicle bounding box
- timestamp
- frame reference where available

---

## Output

The normalized ANPR output should contain:

- observation_id
- camera_id
- stream_session_id
- track_id
- plate_text
- normalized_plate_text
- plate_confidence
- OCR_confidence
- detection_confidence
- timestamp
- bounding_box
- model metadata

---

## Important Rule

ANPR must not create a permanent vehicle identity.

A plate observation is evidence associated with a track.

---

## Multiple Observations

The same vehicle may produce multiple plate observations:

Track 42
    ├── Observation 1 → GJ01AB1234
    ├── Observation 2 → GJ01AB1234
    └── Observation 3 → GJ01AB1234

Later logic may aggregate these observations.

Do not assume one frame equals one final plate result.

---

## Temporal Aggregation

Multiple observations from the same track may be combined to improve confidence.

For example:

Frame 1 → GJ01AB123?
Frame 2 → GJ01AB1234
Frame 3 → GJ01AB1234

The system may select the strongest consistent observation.

Do not implement complex identity logic unless required.

---

## Camera Isolation

ANPR observations must retain:

camera_id

and:

stream_session_id

---

## Cross-Camera

Do not automatically merge observations from different cameras.

Cross-camera correlation belongs to Phase 6+.

---

## No Watchlist

ANPR must not determine whether a plate is wanted, suspicious, stolen, or otherwise flagged.

Watchlist processing belongs to a later phase.

---

## No Alerts

ANPR must not directly generate police alerts.

It produces normalized observations.

Later event-processing logic consumes them.