# Computer Vision Performance Skill

## Purpose

Define how AI video-processing performance is measured and optimized.

---

## Do Not Optimize Blindly

First establish a baseline.

Measure:

- input FPS
- decoded FPS
- inference FPS
- end-to-end latency
- queue depth
- dropped frames
- CPU utilization
- GPU utilization
- GPU memory
- RAM usage

---

## Important Metrics

### Input FPS

Frames received from the camera.

### Decode FPS

Frames successfully decoded.

### Inference FPS

Frames processed by the AI model.

### Detection Latency

Time required for inference.

### End-to-End Latency

Time from source frame timestamp to generated detection event.

---

## Example

Camera:

25 FPS

AI:

5 FPS

This does NOT necessarily mean the stream is only 5 FPS.

It means:

25 FPS input
+
5 FPS AI inference

---

## CPU/GPU

Support:

CPU
CUDA GPU

Device selection should be configurable.

Example:

AI_DEVICE=auto

Possible values:

auto
cpu
cuda

Do not make GPU mandatory for local development.

---

## Batching

Do not introduce batching automatically.

For real-time CCTV analytics, batching can increase throughput but may increase latency.

Benchmark before choosing.

---

## Model Size

Evaluate model choice using:

- detection accuracy
- inference latency
- GPU memory
- throughput

Do not choose a model solely because it has the highest accuracy.

---

## Resolution

Higher inference resolution may improve detection of small objects but increases computation.

Benchmark relevant resolutions.

---

## Frame Skipping

Frame skipping is allowed for inference.

Never silently drop frames without measuring the impact.

---

## Queue Monitoring

Monitor queue depth.

A continuously growing queue indicates that:

input rate > processing rate

Possible responses:

- reduce inference FPS
- reduce inference resolution
- optimize model
- add GPU
- distribute processing

Do not simply increase queue size indefinitely.

---

## Multi-Camera Scaling

Measure performance with increasing camera counts.

Recommended progression:

1 camera
→ 3 cameras
→ 5 cameras
→ 10 cameras
→ 30 cameras
→ 50 cameras

Record:

- total FPS
- per-camera FPS
- GPU utilization
- latency
- dropped frames

---

## Optimization Order

Prefer:

1. Correctness
2. Measurement
3. Frame sampling
4. Preprocessing optimization
5. Model optimization
6. Hardware acceleration
7. Parallelization
8. Distributed processing

Do not introduce distributed infrastructure before identifying the bottleneck.

---

## Reporting

Every performance claim must include:

- hardware
- model
- resolution
- input FPS
- inference FPS
- number of cameras
- measurement duration
- relevant configuration