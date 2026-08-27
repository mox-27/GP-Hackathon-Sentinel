# Stream Probing Skill

## Purpose

Determine actual runtime characteristics of Sentinel CCTV streams.

---

## Why Probing Is Required

Sentinel camera metadata may be incomplete or unavailable.

For example:

codec = ""
width = 0
height = 0
fps = 0

while:

live = true

Therefore the application must not assume missing metadata represents a broken camera.

---

## Probe Information

Where available, determine:

- video codec
- width
- height
- FPS
- pixel format
- time base
- stream index
- bitrate if available

---

## Declared vs Runtime

Keep two concepts separate.

Declared metadata:

Sentinel API

Runtime metadata:

FFmpeg/stream probe

Do not silently overwrite declared values with runtime values.

---

## FPS

FPS may be represented using rational values.

For example:

25/1
25 FPS

12.5 FPS may appear as:

25/2

Do not assume FPS is always an integer.

---

## Resolution

Validate:

width > 0
height > 0

Do not fabricate values.

---

## Codec

Normalize codec names only at the internal representation boundary.

Examples:

h264
hevc

Preserve original information when useful for diagnostics.

---

## Probe Failure

A failed probe does not necessarily mean the camera is permanently offline.

Possible causes:

- temporary network failure
- camera restart
- malformed stream
- timeout

Report the appropriate stream state.

---

## Testing

Test streams with:

- H.264
- HEVC
- different resolutions
- different FPS
- missing Sentinel metadata