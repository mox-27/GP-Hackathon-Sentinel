# Model Management Skill

## Purpose

Define how AI models are loaded, configured, replaced, and monitored.

---

# 1. Model Abstraction

The application must not depend directly on one model implementation.

Use an abstraction such as:

DetectorModel
    ├── load()
    ├── infer(frame)
    └── health()

The concrete implementation may use a YOLO-family model.

---

# 2. Model Configuration

Model configuration should be centralized.

Possible configuration:

AI_MODEL_PATH
AI_DEVICE
AI_CONFIDENCE_THRESHOLD
AI_IOU_THRESHOLD
AI_INPUT_SIZE
AI_INFERENCE_FPS

Do not hard-code these throughout the codebase.

---

# 3. Model Loading

Load the model once per worker/process where appropriate.

Do NOT load the model for every frame.

Bad:

frame
 ↓
load model
 ↓
infer

Correct:

application/worker startup
 ↓
load model
 ↓
many frames
 ↓
inference

---

# 4. Device

Support:

CPU
CUDA

Configuration may use:

AI_DEVICE=auto

Possible values:

auto
cpu
cuda

Do not make CUDA mandatory for development.

---

# 5. Model Files

Large model weights should not be committed to Git unless explicitly required.

Document:

- model name
- model version
- expected location
- download/setup process
- checksum/version where practical

---

# 6. Model Version

Every detection pipeline should be able to identify the model used.

Example:

model_name
model_version

This is important for reproducibility.

---

# 7. Model Failure

Handle:

- missing model
- corrupt model
- unsupported device
- inference failure
- out-of-memory condition

Do not crash all camera processing because one model invocation fails.

---

# 8. Model Replacement

The detector interface should allow a future model to replace the current model without changing:

- stream manager
- camera worker
- ANPR
- event pipeline

---

# 9. Inference Configuration

Thresholds must be configurable.

Do not hard-code:

confidence = 0.5

inside inference logic.

---

# 10. Testing

Use mock detectors for most unit tests.

Do not require model weights for every unit test.

Have separate integration tests for actual model inference.

---

# 11. Phase Boundary

This skill covers model lifecycle and configuration.

It does not implement:

- model training
- custom dataset creation
- ANPR
- OCR
- watchlists