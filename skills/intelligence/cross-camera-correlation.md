# Cross-Camera Correlation Skill

## Purpose

Correlate vehicle observations across different cameras.

---

## Identity Signal

The strongest initial signal is a normalized license plate.

Example:

Camera 6
GJ01AB1234
10:15:01

Camera 13
GJ01AB1234
10:15:08

Potential movement sequence:

Camera 6
→
Camera 13

---

## Important Rule

Same plate does not automatically prove same physical vehicle.

ANPR can contain:

- OCR errors
- false positives
- duplicate plates
- partial reads

Use confidence and temporal consistency.

---

## Camera Topology

Where available, use known camera relationships:

Camera A
    ↓
Camera B
    ↓
Camera C

Do not assume geographic order merely from camera IDs.

---

## Impossible Movement

If:

Camera A
→ Camera B

normally takes:

5 minutes

but observations occur:

1 second apart

do not automatically conclude the vehicle moved between them.

Mark the correlation as uncertain or reject it based on configured rules.

---

## Confidence

Cross-camera correlation should retain:

- plate confidence
- time consistency
- topology consistency

Do not produce unexplained certainty.

---

## Track IDs

Track IDs are camera-local.

Do not reuse them across cameras.

---

## Output

Possible result:

VEHICLE_MOVEMENT

with:

- plate
- source camera
- destination camera
- departure time
- observation time
- confidence
- correlation reason

---

## Phase Boundary

Do not implement advanced re-identification using appearance embeddings yet.

Plate-based correlation is the initial identity mechanism.