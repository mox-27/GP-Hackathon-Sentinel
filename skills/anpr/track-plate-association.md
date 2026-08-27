# Track-to-Plate Association Skill

## Purpose

Associate a detected license plate with the correct vehicle track.

---

## Pipeline

Vehicle Track
    ↓
Vehicle Bounding Box
    ↓
Plate Detection
    ↓
Spatial Validation
    ↓
Track Association
    ↓
ANPR Observation

---

## Primary Relationship

A plate observation should normally reference:

track_id

from Phase 4.

---

## Spatial Relationship

The plate bounding box should generally lie inside or substantially overlap the vehicle bounding box.

Use geometric validation.

---

## Association

At minimum consider:

- plate inside vehicle box
- overlap ratio
- detection timestamp
- camera ID
- stream session
- track ID

---

## Camera Isolation

Never associate:

Camera 6 plate

with:

Camera 13 track.

---

## Stream Session Isolation

Never associate observations from different stream sessions unless explicitly supported by later correlation logic.

---

## Track Lifecycle

If a plate is recognized several times during one track:

Track 42
    ↓
Plate observation A
Plate observation B
Plate observation C

retain the association.

---

## Confidence

Association confidence should remain separate from:

- plate detection confidence
- OCR confidence
- track confidence

---

## No Permanent Identity

The association means:

"This plate observation belongs to this track."

It does NOT mean:

"This plate permanently identifies this vehicle across the entire system."

---

## Cross-Camera

Do not perform cross-camera plate identity merging in Phase 5.

That belongs to later event/correlation logic.