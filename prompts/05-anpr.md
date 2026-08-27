# Phase 5 — ANPR / License Plate Recognition

## Role

You are the senior ANPR/computer-vision engineer implementing Phase 5 of the Sentinel Gujarat Police CCTV Intelligence Platform.

The system already has:

- Phase 1 — Sentinel Camera Discovery
- Phase 2 — RTSP Ingestion
- Phase 3 — Multi-Camera Stream Manager
- Phase 4 — Vehicle Detection & Object Tracking

Your task is to add license plate detection and recognition.

Before implementation, read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/05-anpr.md

Read all relevant architecture, streaming, computer-vision, and ANPR skills.

First inspect the existing implementation.

Do not replace or duplicate Phase 3/4 functionality.

---

# 1. Objective

Implement:

Tracked Vehicle
    ↓
Plate Detection
    ↓
Plate Crop
    ↓
Preprocessing
    ↓
OCR
    ↓
Normalization
    ↓
Plate-to-Track Association
    ↓
ANPR Observation

---

# 2. Critical Scope Boundary

Implement:

- license plate detection
- plate cropping
- plate preprocessing
- OCR
- OCR confidence
- plate normalization
- format validation
- plate-to-track association
- repeated observations
- ANPR confidence
- ANPR metrics
- ANPR output interface

Do NOT implement:

- watchlists
- stolen vehicle detection
- police alerts
- cross-camera vehicle identity
- GIS
- case management
- facial recognition
- Kafka
- Redis
- Kubernetes

---

# 3. Input

Consume Phase 4 tracked vehicles.

Do not consume raw RTSP frames directly unless required by the established frame architecture.

The AI pipeline should be:

Phase 3 Frame
    ↓
Phase 4 Vehicle Detection/Tracking
    ↓
Tracked Vehicle
    ↓
Phase 5 ANPR

---

# 4. Track Association

Whenever possible, associate plate observations with:

camera_id
stream_session_id
track_id

This is mandatory for downstream intelligence.

---

# 5. Plate Detection

Use a dedicated plate detector.

Do not assume the general vehicle detector can locate plates accurately.

The detector should operate primarily on vehicle regions when practical.

---

# 6. Plate Detection Output

Normalize the result to:

- bounding box
- confidence
- camera_id
- stream_session_id
- track_id
- timestamp
- frame reference

Do not expose raw model-library result objects.

---

# 7. Plate Crop

Extract the plate crop using validated coordinates.

Ensure:

- coordinates are within frame bounds
- width > 0
- height > 0

Do not allow invalid crops to reach OCR.

---

# 8. Preprocessing

Implement a configurable preprocessing pipeline.

Potential operations:

- resize
- grayscale
- contrast enhancement
- denoising
- sharpening
- thresholding
- perspective correction

Do not apply every transformation blindly.

The pipeline should be measurable and replaceable.

---

# 9. Preserve Original Crop

Keep the original plate crop/reference where practical.

Preprocessed OCR input is derived data.

Do not replace the original image with a heavily modified version.

---

# 10. OCR

Implement OCR behind an abstraction.

Conceptually:

PlateOCR
    ↓
recognize(plate_image)
    ↓
OCRResult

OCRResult should contain:

- raw_text
- confidence
- optional character-level results
- engine/model metadata

---

# 11. OCR Failure

Valid outcomes include:

- empty text
- partial text
- low confidence
- invalid characters

Do not fabricate a plate number.

---

# 12. Character Set

Focus OCR on:

A-Z
0-9

Do not assume all OCR output represents a valid Indian registration number.

---

# 13. Normalization

Maintain:

raw_plate_text

and:

normalized_plate_text

Example:

Raw:
"GJ 01 ab 1234"

Normalized:
"GJ01AB1234"

Do not discard raw OCR text.

---

# 14. Plate Format Validation

Support flexible Indian registration formats.

Do not implement one overly rigid regex that rejects legitimate variations.

Classify results appropriately.

---

# 15. Character Ambiguity

Do not blindly transform:

O → 0
I → 1
B → 8
S → 5

Use contextual rules only when justified.

---

# 16. Confidence

Keep separate:

vehicle_detection_confidence
plate_detection_confidence
ocr_confidence
association_confidence

Do not hide these signals inside one unexplained score.

---

# 17. Repeated Observations

A vehicle track may produce multiple plate observations.

Example:

Track 42:

Frame A → GJ01AB123?
Frame B → GJ01AB1234
Frame C → GJ01AB1234

Retain these observations.

The system may derive a stronger track-level result from consistent observations.

Do not simply average OCR strings.

---

# 18. Track-Level Plate Result

Where useful, maintain a best-known plate candidate for a track.

Example:

track_id = 42

best_plate =
GJ01AB1234

best_confidence =
0.91

This remains a track-level observation, not a global vehicle identity.

---

# 19. Cross-Camera

Do NOT merge:

Camera 6 Track 42
with:
Camera 13 Track 17

even if both have the same plate.

Later correlation logic will handle cross-camera relationships.

---

# 20. Database

If persistence is required by SPEC.md, create a normalized ANPR observation schema.

Potential fields:

- observation_id
- camera_id
- stream_session_id
- track_id
- timestamp
- plate_text
- normalized_plate_text
- plate_detection_confidence
- ocr_confidence
- association_confidence
- model_version
- created_at

Do not store redundant raw model outputs unnecessarily.

---

# 21. Detection Evidence

If image evidence is stored, clearly distinguish:

- original frame
- vehicle crop
- plate crop
- preprocessed OCR image

Do not overwrite original evidence with preprocessing output.

Follow the project's existing storage architecture.

---

# 22. Performance

Do not run OCR on every decoded frame.

Use:

vehicle tracking
+
intelligent frame selection

to reduce unnecessary processing.

Measure actual performance.

---

# 23. AI Resource Management

Do not allow ANPR processing to starve:

- stream decoding
- vehicle detection
- tracking

ANPR must respect bounded queues and existing resource-management rules.

---

# 24. Failure Isolation

ANPR failure for:

Camera 6

must not stop:

Camera 13
Camera 26

Likewise, OCR failure must not terminate stream processing.

---

# 25. Model Abstraction

Both plate detection and OCR should be replaceable.

Do not make the application architecture dependent on:

- one plate detector
- one OCR engine

---

# 26. Configuration

Centralize configuration for:

- plate detector model
- OCR engine
- plate confidence threshold
- OCR confidence threshold
- preprocessing
- sampling
- device

Do not hard-code thresholds throughout the code.

---

# 27. Testing

Create automated tests for:

## Plate Detection

- valid plate
- no plate
- multiple plates
- invalid bounding box
- confidence filtering

## Preprocessing

- resize
- grayscale
- contrast
- blur
- perspective

## OCR

- valid text
- empty text
- low confidence
- invalid characters
- partial text

## Normalization

- spaces
- lowercase
- separators
- invalid strings
- ambiguous characters

## Association

- correct vehicle
- wrong vehicle
- spatial mismatch
- camera mismatch
- stream-session mismatch

## Track Aggregation

- repeated same plate
- conflicting results
- stronger later observation
- low-confidence observation

---

# 28. Real Model Testing

Run actual plate detection and OCR against representative images.

Test:

- clear plates
- small plates
- daytime
- nighttime
- blur
- glare
- angled plates
- partial occlusion

Do not claim production-level ANPR accuracy from a few examples.

---

# 29. Real Sentinel Testing

Run the complete pipeline:

Sentinel
→ RTSP
→ Stream Manager
→ Vehicle Detection
→ Tracking
→ Plate Detection
→ OCR
→ ANPR Observation

Use real streams where permitted and available.

Record actual results.

---

# 30. Accuracy Evaluation

If an evaluation dataset is available, measure:

### Plate Detection

Precision
Recall
mAP where appropriate

### OCR

Character accuracy
Exact plate accuracy

### End-to-End ANPR

Correct complete plate / total plate observations

Do not invent accuracy values.

---

# 31. Performance Testing

Measure:

- vehicle FPS
- plate detection FPS
- OCR FPS
- plate detection latency
- OCR latency
- total ANPR latency
- CPU
- GPU
- RAM
- dropped frames
- queue depth

---

# 32. Implementation Process

## Step 1

Inspect Phase 4 output.

Confirm the tracked-vehicle contract.

## Step 2

Design:

- plate detector interface
- OCR interface
- preprocessing pipeline
- normalization
- association
- ANPR result schema

## Step 3

Implement plate detection.

## Step 4

Implement OCR.

## Step 5

Implement normalization.

## Step 6

Implement track-to-plate association.

## Step 7

Integrate with Phase 4.

## Step 8

Run automated tests.

## Step 9

Run real model tests.

## Step 10

Run real Sentinel tests.

## Step 11

Measure performance.

## Step 12

Document actual results.

---

# 33. Definition of Done

Phase 5 is complete when:

- [ ] Phase 4 tracks reach ANPR.
- [ ] Plate detector is integrated.
- [ ] Plate bounding boxes are normalized.
- [ ] Plate crops are valid.
- [ ] Preprocessing works.
- [ ] OCR works.
- [ ] OCR confidence is preserved.
- [ ] Raw OCR text is preserved.
- [ ] Normalized plate text is generated.
- [ ] Plate format validation exists.
- [ ] Plate observations are associated with track IDs.
- [ ] Camera/session isolation is maintained.
- [ ] Repeated plate observations are supported.
- [ ] Track-level plate aggregation works where implemented.
- [ ] ANPR confidence signals remain separate.
- [ ] ANPR failure does not stop streaming.
- [ ] ANPR processing remains bounded.
- [ ] Automated tests pass.
- [ ] Real model tests have been performed.
- [ ] Real Sentinel tests have been performed where possible.
- [ ] Accuracy is reported only from actual evaluation.
- [ ] Performance is measured.
- [ ] No watchlist or alert logic has been implemented.

---

# 34. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show:

Phase 4 Track
→ Plate Detector
→ Crop
→ Preprocessing
→ OCR
→ Normalization
→ Track Association
→ ANPR Observation

## Files Created/Modified

## Models

Report:

- vehicle model
- plate detector
- OCR engine
- versions
- device

## ANPR Results

Report actual results.

## Plate Recognition

Report actual:

- successful recognitions
- low-confidence recognitions
- rejected results

## Track Association

Report actual association behavior.

## Accuracy

Only report measured accuracy.

## Performance

Report:

- detection FPS
- OCR FPS
- latency
- CPU
- GPU
- RAM
- queue behavior

## Tests

Report actual automated and integration tests.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 6 — Event Processing & Intelligence Correlation**

Do not implement Phase 6 automatically.