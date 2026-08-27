# Camera Metadata Validation Skill

## Purpose

Validate Sentinel camera records without incorrectly rejecting cameras whose runtime metadata is unavailable.

---

# 1. Validation Philosophy

Distinguish between:

INVALID

and:

UNKNOWN / UNAVAILABLE

Example:

width = 0

does not necessarily mean:

invalid camera

It may mean:

width unavailable from Sentinel metadata.

---

# 2. Camera ID

`id` is required.

Reject a camera record when:

- id is completely missing
- id cannot be represented by the application's identifier type
- id is unusable as a stable identifier

---

# 3. Name

Name should be treated as descriptive metadata.

Do not use it for identity.

Missing name should not necessarily invalidate an otherwise usable camera record unless the application's schema explicitly requires it.

---

# 4. Location

Preserve the original Sentinel location string.

Do not fabricate a location.

Do not automatically convert textual location into coordinates during Phase 1.

---

# 5. Live

`live` should be interpreted as Sentinel-reported status.

It must not be treated as proof that our application can connect to the stream.

---

# 6. Codec

Accepted known values may include:

h264
hevc

Empty codec is allowed.

Unknown codec strings should be preserved rather than silently rewritten.

Runtime codec detection belongs to Phase 2.

---

# 7. Resolution

Valid positive values:

width > 0
height > 0

Zero may represent unavailable metadata.

Do not replace zero with a guessed resolution.

---

# 8. FPS

Positive FPS values are usable.

Zero may represent unavailable metadata.

Do not replace zero with a guessed value.

Negative FPS is invalid.

---

# 9. Bitrate

Positive bitrate is usable.

Zero may represent unavailable metadata.

Do not fabricate bitrate.

---

# 10. Bits Per Pixel

Treat as metadata.

Zero may represent unavailable data.

Do not use it as the primary source for runtime bandwidth measurement.

---

# 11. URLs

Validate URL fields according to their expected form.

Potential fields:

rtsp_url
webrtc_url
hls_live_url

An absent URL should be handled according to its role rather than automatically invalidating the complete camera.

---

# 12. Unknown vs Invalid

Use this conceptual distinction:

UNKNOWN:

codec = ""
width = 0
height = 0
fps = 0

INVALID:

negative width
negative height
negative FPS
malformed camera ID

---

# 13. Validation Output

Validation should provide actionable information.

Example:

valid = true

warnings:
- codec unavailable
- resolution unavailable
- FPS unavailable

Do not simply return:

valid = false

for every missing optional field.

---

# 14. Testing

Test:

- complete valid camera
- missing ID
- empty codec
- zero resolution
- zero FPS
- zero bitrate
- negative resolution
- negative FPS
- malformed URL
- missing optional fields

---

# 15. Phase Boundary

Do not:

- probe streams
- connect to cameras
- infer missing metadata
- run FFmpeg
- run OpenCV
- run AI