# FFmpeg Skill

## Purpose

Define FFmpeg usage for Sentinel RTSP stream ingestion.

---

## Responsibilities

FFmpeg may be used for:

- RTSP connection
- demuxing
- decoding
- stream probing
- codec handling
- frame extraction

---

## Transport

Use RTSP over TCP.

Conceptually:

RTSP
    ↓
FFmpeg
    ↓
Decoded video frames

---

## Codec Support

FFmpeg must support:

- H.264
- H.265 / HEVC

Do not assume one codec.

---

## Stream Probing

Use FFmpeg probing to determine actual runtime properties where possible.

Important properties:

- codec
- width
- height
- FPS
- pixel format
- stream time base
- duration if applicable

---

## Sentinel Metadata

Sentinel metadata is useful as declared metadata.

However, runtime probing is authoritative for actual stream properties.

Do not blindly trust:

- declared codec
- declared width
- declared height
- declared FPS

when runtime probing can determine them.

---

## Process Lifecycle

The implementation must handle:

- FFmpeg startup
- FFmpeg running
- FFmpeg unexpected exit
- FFmpeg termination
- stderr output
- reconnect

---

## Logging

Capture useful FFmpeg diagnostics.

Do not expose:

- credentials
- sensitive URLs
- secrets

---

## Error Handling

FFmpeg errors must be associated with:

- camera ID
- stream session
- error category

Do not terminate the entire service because one FFmpeg process fails.

---

## Phase 2

Focus on reliable decoding.

Do not implement AI inference.