# Sentinel Camera API Skill

## Purpose

Define the exact camera API contract used by the Sentinel integration.

---

# 1. Endpoint

Camera discovery endpoint:

GET /api/ingest

The response contains:

{
    "cameras": [...]
}

---

# 2. Camera Object

A camera record may contain:

- id
- number
- name
- location
- codec
- live
- width
- height
- fps
- bitrate_kbps
- bits_per_pixel
- rtsp_url
- webrtc_url
- hls_live_url

---

# 3. Example

A camera may conceptually look like:

{
    "id": "6",
    "number": 6,
    "name": "Camera 6",
    "location": "06 Timbavadi gate-Junagadh",
    "codec": "hevc",
    "live": true,
    "width": 1920,
    "height": 1080,
    "fps": 25.0,
    "bitrate_kbps": 1923,
    "bits_per_pixel": 0.0371,
    "rtsp_url": "...",
    "webrtc_url": "...",
    "hls_live_url": "..."
}

The actual response supplied during development contains this camera information.

---

# 4. Important Metadata Behavior

Some cameras may contain:

codec = ""

width = 0
height = 0
fps = 0.0
bitrate_kbps = 0
bits_per_pixel = 0.0

while:

live = true

Treat these values as unknown/unavailable metadata.

Do not automatically classify the camera as offline.

---

# 5. Camera ID

Use:

id

as the internal primary identifier.

Convert it into the application's chosen identifier type consistently.

Do not derive identity from:

number
name
location

---

# 6. Number

The `number` field is display/metadata information.

Do not assume:

number == location numbering

or use it as the primary key.

---

# 7. Location

The API currently provides a textual location.

Example:

"06 Timbavadi gate-Junagadh"

Store the original location string.

Do not attempt to automatically infer latitude/longitude from the text during Phase 1.

Geocoding belongs to a later decision/phase.

---

# 8. Codec

The response may provide:

h264
hevc

It may also be empty.

Normalize codec strings only where required, but preserve the original declared value.

Do not perform stream decoding in Phase 1.

---

# 9. Resolution

Fields:

width
height

may contain valid values or zero.

Zero should be represented internally as unknown/null where appropriate.

Do not fabricate dimensions.

---

# 10. FPS

`fps` may be zero when unavailable.

Do not replace zero with an assumed FPS such as:

25
30

unless explicitly configured as a later fallback.

---

# 11. Bitrate

Fields:

bitrate_kbps
bits_per_pixel

are metadata.

Do not use them as authoritative network measurements.

Actual runtime values should be measured during the streaming phase.

---

# 12. Live Status

`live` indicates the status reported by Sentinel.

It is not equivalent to successful runtime connection from our application.

Keep:

sentinel_live_status

separate from future:

stream_connection_status

---

# 13. Stream URLs

Store:

rtsp_url
webrtc_url
hls_live_url

as provided.

Do not modify URLs unless the Sentinel integration specification explicitly requires transformation.

Do not test/open the streams as part of Phase 1.

---

# 14. HLS Relative URLs

If `hls_live_url` is relative rather than absolute:

Store the original API value.

If an absolute URL is required later, construct it using the configured Sentinel base URL.

Do not silently replace the original value.

---

# 15. Validation

Required:

id

Recommended:

name
location
live

Optional/possibly unavailable:

codec
width
height
fps
bitrate_kbps
bits_per_pixel
rtsp_url
webrtc_url
hls_live_url

The exact required/optional policy must remain consistent with the implementation.

---

# 16. Phase Boundary

This skill covers API parsing and normalization only.

Do not:

- connect to RTSP
- decode video
- inspect actual codec
- probe resolution
- calculate actual FPS
- run AI

Those belong to later phases.