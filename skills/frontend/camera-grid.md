# Camera Grid Skill

## Purpose

Display operational camera status and live feeds where supported.

---

## Camera Card

A camera card may contain:

- camera name
- camera ID
- location
- stream status
- FPS
- last frame
- AI status

---

## Live Video

If live video is implemented, use the project's supported video transport.

Do not create a second video-processing pipeline in the browser.

---

## Stream Architecture

Browser:

Frontend
    ↓
Backend/video gateway
    ↓
Camera stream

The frontend must not directly manage RTSP credentials.

---

## RTSP

Never expose RTSP URLs containing credentials to the browser.

---

## Camera Failure

Show:

OFFLINE

or:

RECONNECTING

rather than a broken/blank video tile without explanation.

---

## Scalability

Do not automatically open every camera stream simultaneously.

Large camera grids should use:

- pagination
- virtualization
- selected-camera playback
- thumbnails

where appropriate.

---

## AI Overlay

If bounding boxes are shown:

- use normalized backend coordinates
- associate overlay with correct camera/frame
- do not run detection in the browser

---

## No Frontend AI

Do not load YOLO/PyTorch models into the dashboard.