# TensorRT Skill

## Purpose

Optimize supported neural-network inference on NVIDIA GPUs.

---

## Baseline

Measure normal inference first.

---

## Optimization

Possible optimization:

PyTorch/ONNX
    ↓
TensorRT
    ↓
GPU inference

---

## Precision

Evaluate:

FP32
FP16
INT8

Do not use lower precision without validating output quality.

---

## Model Compatibility

Verify that the selected models are compatible with the TensorRT version.

---

## Accuracy

Optimization must not introduce unacceptable accuracy degradation.

---

## Benchmark

Compare:

- latency
- throughput
- GPU memory
- accuracy

---

## Reproducibility

Document:

- model version
- TensorRT version
- CUDA version
- GPU
- optimization settings

---

## Optional

TensorRT is optional unless measured requirements justify it.