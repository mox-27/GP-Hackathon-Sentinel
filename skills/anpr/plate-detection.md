# Plate Detection Skill

## Purpose

Detect license-plate regions within tracked vehicle imagery.

---

## Input

Prefer the vehicle bounding box from Phase 4.

Conceptually:

Full Frame
    ↓
Vehicle Track
    ↓
Vehicle Crop
    ↓
Plate Detector

This reduces unnecessary search across the entire frame.

---

## Detector

Use a dedicated license-plate detector.

Do not assume the general vehicle detector can accurately locate plates.

---

## Output

A plate detection should contain:

- bounding box
- confidence
- plate crop reference
- camera_id
- stream_session_id
- track_id
- timestamp

---

## Coordinate System

Clearly distinguish:

Full-frame coordinates

from:

Vehicle-crop coordinates

from:

Plate-crop coordinates.

Convert coordinates explicitly.

---

## Bounding Box

Validate:

x1 < x2
y1 < y2

Clamp coordinates to valid image boundaries.

---

## Multiple Plates

A vehicle crop may theoretically contain multiple candidate regions.

Do not blindly assume the first detection is correct.

Use confidence and spatial reasoning where appropriate.

---

## Confidence

Plate detector confidence must remain separate from OCR confidence.

Example:

plate_detection_confidence = 0.91

OCR confidence = 0.76

Do not combine them without a defined methodology.

---

## Small Plates

Small plate regions are difficult to recognize.

Do not claim accurate recognition solely because plate detection succeeded.

---

## Testing

Test:

- clear plate
- small plate
- blurred plate
- angled plate
- partially occluded plate
- no plate
- multiple candidate regions