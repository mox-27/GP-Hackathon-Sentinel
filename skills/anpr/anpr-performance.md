# ANPR Performance Skill

## Purpose

Measure ANPR performance without sacrificing stream stability.

---

## Metrics

Measure:

- plate detections per second
- OCR operations per second
- OCR latency
- plate detection latency
- total ANPR latency
- successful recognitions
- rejected recognitions
- low-confidence results
- CPU
- GPU
- memory

---

## Do Not OCR Every Frame

ANPR should not automatically run on every decoded frame.

Use tracked vehicles and intelligent sampling.

---

## Plate Sampling

Possible strategy:

Vehicle Track
    ↓
Select suitable frames
    ↓
Plate Detection
    ↓
OCR

Prefer frames where:

- vehicle is sufficiently visible
- plate region is large enough
- motion blur is limited
- detection confidence is high

---

## Track-Level Optimization

If a reliable plate has already been recognized for a track, unnecessary repeated OCR can be reduced.

However, retain enough observations to verify consistency.

---

## GPU

Plate detection may use GPU.

OCR may use CPU or GPU depending on the chosen engine.

Measure actual resource usage.

---

## Latency

Track:

frame timestamp
→
plate detection
→
OCR
→
normalized observation

Do not hide processing delays.

---

## Scaling

Test:

1 camera
→
3 cameras

before making claims about larger deployments.

---

## Accuracy

Do not claim ANPR accuracy without a representative evaluation dataset.

Measure separately:

- plate detection accuracy
- OCR recognition accuracy
- complete plate accuracy

---

## Phase Boundary

Performance optimization must not introduce:

- Kafka
- Redis
- Kubernetes

without a demonstrated requirement.