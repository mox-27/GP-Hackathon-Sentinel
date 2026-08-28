# Scaling Skill

## Purpose

Determine the practical camera capacity of the system.

---

## Scaling Levels

Test:

1 camera
3 cameras
5 cameras
10 cameras
20 cameras

Continue only when hardware permits.

---

## Measure

For every level record:

- camera count
- input FPS
- AI FPS
- total throughput
- latency
- CPU
- RAM
- GPU
- GPU memory
- dropped frames
- reconnects

---

## Bottleneck

Identify the limiting resource:

- CPU
- GPU
- RAM
- network
- decoder
- inference
- OCR
- database

---

## Stability

A system is not considered scalable merely because it produces frames.

It must remain stable.

---

## Target

Determine:

maximum stable camera count

for the tested hardware and configuration.

---

## Do Not Extrapolate

Do not claim:

"supports 100 cameras"

because:

"10 cameras worked."

Report:

"10 cameras were successfully tested on X hardware."

---

## Capacity Planning

If production deployment requires more cameras:

estimate additional hardware based on measurements.