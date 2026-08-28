# NVIDIA DeepStream Evaluation Skill

## Purpose

Determine whether NVIDIA DeepStream provides a measurable benefit for Sentinel.

---

## Important

DeepStream is an optimization/deployment option.

It is NOT a mandatory architectural dependency.

---

## Baseline

First measure:

FFmpeg
+
OpenCV
+
YOLO

---

## Candidate Pipeline

RTSP
 ↓
GStreamer
 ↓
DeepStream
 ↓
NVDEC
 ↓
Batching
 ↓
Inference
 ↓
Tracking
 ↓
Metadata
 ↓
ANPR

---

## Evaluate

Compare against baseline:

- camera count
- FPS
- latency
- CPU
- GPU utilization
- GPU memory
- RAM
- dropped frames
- stability

---

## Decision

Adopt DeepStream only if it provides a meaningful measured advantage or is explicitly required by deployment requirements.

---

## Do Not

Do not add DeepStream merely because it is considered production-grade.

Do not rewrite the entire application solely to use DeepStream.

---

## Architecture

Keep application-level interfaces independent of DeepStream.

Example:

FrameSource
    ├── FFmpegSource
    └── DeepStreamSource

---

## Hackathon

For a hackathon demo, reliability and demonstrability are more important than unnecessary infrastructure complexity.