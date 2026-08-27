# Frame Processing Skill

## Purpose

Define efficient and reliable frame processing between stream ingestion and AI inference.

---

## Pipeline

Stream Decoder
    ↓
Decoded Frame
    ↓
Frame Metadata
    ↓
Sampling
    ↓
Preprocessing
    ↓
AI Inference

---

## Frame Metadata

Every frame entering AI processing must retain:

- camera_id
- stream_session_id
- timestamp
- PTS where available
- width
- height
- source FPS

Do not strip metadata during conversion.

---

## Frame Sampling

Do not assume that every decoded frame must be sent to the AI model.

For example:

25 FPS input
    ↓
5 FPS inference

may be sufficient for an initial implementation.

Inference FPS must be configurable.

Example:

AI_INFERENCE_FPS=5

---

## Important

Frame sampling affects AI processing only.

It must NOT modify the original camera stream.

The ingestion layer should continue receiving the source stream normally.

---

## Sampling Strategies

Possible strategies:

1. Fixed FPS sampling
2. Every Nth frame
3. Time-based sampling
4. Adaptive sampling

Start with simple configurable fixed-rate sampling.

Do not implement complex adaptive sampling until measurement shows it is necessary.

---

## Backpressure

AI processing may be slower than stream decoding.

Never allow an unlimited frame queue.

Use bounded queues.

Example:

Decoder
    ↓
Bounded Queue
    ↓
AI Worker

If the queue becomes full, use a documented frame-drop strategy.

For real-time analytics, stale frames are generally less useful than recent frames.

---

## Frame Copies

Avoid unnecessary frame copies.

Video frames can consume significant memory.

Only create copies when required by:

- preprocessing
- model input
- evidence extraction
- plate processing later

---

## Resolution

Do not assume a single input resolution.

Sentinel cameras may provide different resolutions.

The AI pipeline may resize frames for inference.

However, retain original dimensions in metadata.

Example:

Original:
2560×1440

Inference:
1280×720

Detection coordinates must be correctly mapped back to the original frame when evidence is required.

---

## Color Format

Clearly define the expected frame format at every boundary.

Example:

Decoder
→ BGR frame
→ preprocessing
→ model tensor

Do not perform repeated unnecessary color conversions.

---

## Invalid Frames

Detect and discard:

- null frames
- zero-sized frames
- malformed frames

Log sufficient information for debugging.

Do not terminate the complete stream worker because of one invalid frame.

---

## Timestamp

Frame sampling must preserve the timestamp/PTS associated with the selected frame.

Never assign a new timestamp merely because the frame was sampled.

---

## Testing

Test:

- 25 FPS input
- 12.5 FPS input
- different resolutions
- sampling
- queue overflow
- frame dropping
- invalid frames
- timestamp propagation
- metadata propagation