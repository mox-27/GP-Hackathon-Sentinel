# Streaming Resource Management Skill

## Purpose

Prevent multi-camera streaming from exhausting CPU, memory, GPU, file descriptors, or FFmpeg processes.

---

## Resources

Monitor:

- CPU
- RAM
- GPU where applicable
- FFmpeg processes
- network connections
- frame queues
- file descriptors

---

## Per-Camera Resources

Every worker may consume:

- one stream connection
- decoder resources
- queue memory
- frame buffers

Resource usage must be bounded.

---

## Concurrency

Do not create unlimited workers.

The system must have a configurable maximum concurrency.

Example:

MAX_STREAM_WORKERS

---

## Startup Strategy

Do not assume all cameras should connect simultaneously without control.

For larger camera counts, controlled startup may be necessary.

---

## Memory

Decoded frames are expensive.

Avoid:

- unlimited queues
- unnecessary frame copies
- retaining complete frame history

---

## CPU

Do not decode the same stream multiple times unnecessarily.

One camera should normally have one primary decoding pipeline.

---

## FFmpeg Processes

Track every FFmpeg process created by the application.

On shutdown:

- terminate child processes
- wait for termination
- clean up resources

Do not leave orphaned FFmpeg processes.

---

## Resource Failure

If resources become constrained:

- report the condition
- protect already-running streams
- avoid uncontrolled worker creation

Do not silently degrade.

---

## Scaling

Measure first.

Do not introduce:

- Kubernetes
- Kafka
- Redis

just because multiple cameras exist.
