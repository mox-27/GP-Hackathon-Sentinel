# RTSP Streaming Skill

## Purpose

Define reliable RTSP connectivity for Sentinel CCTV streams.

---

## Input

RTSP URLs originate from the Phase 1 camera registry.

Never hard-code camera RTSP URLs.

Flow:

Camera Registry
    ↓
camera.rtsp_url
    ↓
RTSP Connector

---

## Transport

Use RTSP over TCP for initial Sentinel processing.

Do not default to UDP.

---

## Supported Codecs

The system must account for:

- H.264
- H.265 / HEVC

Do not assume all Sentinel cameras use the same codec.

---

## Stream Properties

The system must support different:

- resolutions
- frame rates
- codecs
- bitrates

Do not hard-code:

1920×1080
25 FPS
H.264

as universal assumptions.

---

## Connection

The RTSP connector must support:

- finite connection timeout
- read timeout where applicable
- controlled reconnect
- graceful shutdown
- connection state

---

## Connection State

Use explicit states such as:

DISCONNECTED
CONNECTING
CONNECTED
RECONNECTING
ERROR
STOPPED

---

## Camera Isolation

A failed camera must not terminate other camera connections.

Example:

Camera 6 fails

must not terminate:

Camera 13
Camera 26

---

## Credentials

RTSP URLs may contain credentials.

Never log credentials.

Redact sensitive portions of URLs before logging.

---

## Phase 2 Boundary

This skill covers RTSP connectivity.

It does NOT implement:

- YOLO
- object detection
- tracking
- ANPR
- OCR
- watchlists
- cross-camera correlation