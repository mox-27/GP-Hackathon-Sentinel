# GPU Acceleration Skill

## Purpose

Measure and optimize AI processing on NVIDIA hardware.

---

## CPU Baseline

Always establish a CPU baseline before GPU optimization.

Measure:

- inference latency
- FPS
- CPU
- RAM

---

## GPU

Measure:

- GPU utilization
- GPU memory
- inference latency
- throughput

---

## CUDA

Verify:

- driver compatibility
- CUDA compatibility
- framework compatibility

---

## Optimization

Possible optimizations:

- reduced input size
- FP16
- batching
- TensorRT
- GPU decoding
- frame sampling

---

## Principle

Do not optimize without measurement.

---

## Memory

Monitor GPU memory carefully.

Avoid loading unnecessary duplicate models.

---

## Failure

If GPU becomes unavailable:

The system should fail gracefully or fall back to CPU where supported.

---

## Reporting

Report actual measurements.

Do not claim theoretical GPU performance.