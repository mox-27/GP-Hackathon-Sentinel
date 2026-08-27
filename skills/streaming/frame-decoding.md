# Frame Decoding Skill

## Purpose

Define how decoded video frames are represented and delivered to downstream processing.

---

## Pipeline

RTSP
    ↓
FFmpeg
    ↓
Decoder
    ↓
Decoded Frame
    ↓
Frame Object
    ↓
Downstream Consumer

---

## Frame Object

Every decoded frame must retain:

- frame data
- camera_id
- stream_session_id
- PTS
- timestamp information where available
- width
- height
- pixel format

---

## Frame Data

The frame representation must be clearly defined.

For example:

BGR
RGB
YUV

Do not repeatedly convert between formats without a reason.

---

## Resolution

The original stream resolution must remain available.

If a downstream consumer resizes the image later, the original dimensions must not be lost.

---

## Frame Number

A local sequential frame counter may be maintained.

However:

frame_number

must not replace:

PTS

or:

source timestamp.

---

## Invalid Frames

Handle:

- null frames
- empty frames
- malformed decoded frames
- unexpected pixel formats

One invalid frame must not terminate the stream.

---

## Memory

Avoid retaining unlimited decoded frames.

Frames should move through a bounded processing interface.

---

## Downstream Boundary

Phase 2 produces decoded frames.

Phase 3 will manage multi-camera frame workers and lifecycle.

Do not add AI processing here.

---

## Testing

Verify:

- frames are decoded
- dimensions are correct
- frame data is valid
- metadata is preserved
- PTS is propagated
- invalid frames are handled