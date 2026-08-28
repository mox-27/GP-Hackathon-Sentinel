# Frontend Performance Skill

## Purpose

Keep the command-center UI responsive.

---

## Camera Grid

Do not render hundreds of live video streams simultaneously.

Use:

- pagination
- virtualization
- selected-camera view

---

## API

Paginate:

- events
- alerts
- investigations

---

## Realtime

Avoid creating one persistent connection per camera.

Prefer centralized updates.

---

## Images

Do not continuously download full-resolution evidence images.

Use thumbnails and load full-resolution evidence on demand.

---

## Map

Do not render thousands of unnecessary markers at once.

Use clustering where appropriate.

---

## Performance Metrics

Measure:

- initial load
- API latency
- render time
- memory
- realtime update latency