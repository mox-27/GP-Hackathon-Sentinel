# Sentinel — Gujarat Police CCTV Intelligence Platform

## 1. Project Overview

Sentinel is a unified CCTV intelligence platform designed for the Gujarat Police hackathon.

The system integrates heterogeneous CCTV streams, performs AI-based video analytics, extracts vehicle/license-plate information, correlates detections across cameras, matches entities against watchlists, reconstructs movement histories, and presents actionable intelligence through a GIS-enabled police dashboard.

The system must support the hackathon evaluation scenario involving approximately 50 heterogeneous CCTV feeds and must have an architecture capable of scaling toward the stated large-scale deployment target.

---

## 2. Primary Objective

The primary demonstrable use case is:

Given a target vehicle registration number, the system must:

1. Identify occurrences of the vehicle across available CCTV feeds.
2. Record the camera and timestamp for every occurrence.
3. Associate the detection with the camera's geographic information.
4. Construct a chronological movement history.
5. Display the movement route on a GIS map.
6. Correlate the vehicle with a representative watchlist.
7. Generate an alert when a relevant watchlist match occurs.

---

## 3. Secondary Objectives

The platform should additionally support:

- Camera registry
- Live camera monitoring
- Vehicle detection
- Person detection where applicable
- License plate detection
- OCR/ANPR
- Object tracking
- Cross-camera correlation
- Watchlist matching
- Alert management
- GIS visualization
- Camera health monitoring
- Audit logging
- Role-based access control
- Scalable stream processing

---

## 4. Sentinel Camera Integration

The Sentinel `/api/ingest` endpoint provides camera metadata.

The observed response contains:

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

Example camera characteristics include:

- H.264
- HEVC/H.265
- 1280×720
- 1280×960
- 1920×1080
- 2560×1440
- varying FPS
- varying bitrate

Some returned metadata fields may be zero or empty even when `live` is true.

Therefore:

> Runtime stream probing must be treated as authoritative for actual stream properties.

The supplied `/api/ingest` response contains 30 camera entries in the provided dataset.

---

## 5. Stream Protocols

The platform must account for:

- RTSP
- WebRTC
- HLS

### AI processing

RTSP is the initial server-side processing input.

RTSP must use TCP transport.

### Browser viewing

WebRTC should be preferred for low-latency browser viewing where appropriate.

### Playback/fallback

HLS may be used where appropriate for browser compatibility or playback.

---

## 6. Timestamp Requirements

Video timestamps must not be inferred solely from packet/frame arrival time.

The ingestion pipeline must preserve stream presentation timestamps (PTS) where available.

Every AI event must retain:

- camera_id
- timestamp
- PTS where available
- detection information

Stream discontinuities must be detected and handled.

---

## 7. Stream Reliability

The system must tolerate:

- connection failures
- temporary network interruptions
- decoder errors
- camera restarts
- stream discontinuities
- malformed/incomplete streams

The Stream Manager must implement controlled reconnection with backoff.

A failed camera must not terminate the entire processing service.

---

## 8. AI Pipeline

Initial AI pipeline:

Camera Stream
→ Decoder
→ Frame Processor
→ Vehicle Detector
→ Object Tracker
→ License Plate Detector
→ OCR/ANPR
→ Detection Event

The AI pipeline must be modular so models can be replaced without redesigning the entire system.

---

## 9. Detection Event

Every detection should contain, where applicable:

- event_id
- camera_id
- timestamp
- PTS
- object_type
- confidence
- bounding box
- plate_number
- plate_confidence
- snapshot/reference
- latitude
- longitude

---

## 10. Cross-Camera Correlation

The system must correlate observations belonging to the same vehicle.

Primary identifier:

- normalized license plate number

Secondary supporting signals may include:

- vehicle appearance
- vehicle type
- color
- temporal proximity
- camera geography
- tracking information

The system must not assume that a plate OCR result is always correct.

Confidence and evidence should be retained.

---

## 11. Watchlist

The system must support representative watchlist data for demonstration.

Example:

Vehicle:

GJ01AB1234

Status:

STOLEN

When a high-confidence detection matches the watchlist:

Detection
→ Watchlist Match
→ Alert

Alerts should contain:

- alert ID
- severity
- vehicle/person identifier
- camera
- location
- timestamp
- evidence
- reason
- status

---

## 12. GIS

The system must associate cameras with geographic information.

GIS should support:

- camera markers
- camera status
- vehicle movement route
- detection points
- timestamps
- route timeline
- alert locations

---

## 13. Backend

Initial backend:

- Python
- FastAPI

Responsibilities:

- camera APIs
- stream management APIs
- detection APIs
- search
- watchlists
- alerts
- GIS data
- authentication
- audit logs

---

## 14. Database

Primary database:

PostgreSQL

Spatial extension:

PostGIS

Initial entities:

- cameras
- camera_streams
- stream_sessions
- detections
- vehicles
- license_plates
- movement_events
- watchlists
- alerts
- users
- audit_logs

---

## 15. Frontend

Frontend:

- React
- Vite

Primary UI:

- GIS map
- camera grid
- camera viewer
- vehicle search
- movement timeline
- alerts
- watchlists
- camera health

---

## 16. Computer Vision

Initial computer vision stack:

- Python
- OpenCV
- PyTorch
- YOLO-family detector
- OCR/ANPR component

Models must remain replaceable.

Do not tightly couple business logic to a particular model.

---

## 17. Stream Processing

Initial:

- FFmpeg and/or GStreamer

The ingestion architecture must support:

- H.264
- H.265/HEVC
- varying resolutions
- varying frame rates
- reconnection
- timestamp preservation

---

## 18. Scalability

The architecture must explain how the platform can scale beyond the hackathon test environment.

Potential future architecture:

Camera/VMS
→ Regional/Edge Stream Gateway
→ AI Processing
→ Event Platform
→ Central Intelligence Layer
→ GIS/Dashboard

The architecture must avoid assuming that every camera's raw stream is permanently transported to one centralized processing server.

---

## 19. Security

The platform must include:

- authentication
- RBAC
- encrypted communication where applicable
- secrets management
- audit logging
- least-privilege access
- secure database access
- protection of sensitive evidence
- API authorization

---

## 20. Development Rules

1. Build incrementally.
2. Never generate the entire system at once.
3. Never replace working functionality without reason.
4. Never use mock data where a real Sentinel feed is available for the feature being tested.
5. Mock government databases only where actual access is unavailable.
6. Keep services modular.
7. Write tests for important backend logic.
8. Log failures clearly.
9. Preserve timestamps.
10. Never hard-code camera IDs or stream URLs.
11. Camera information must be discovered dynamically.
12. Do not assume metadata values are accurate when runtime probing can verify them.
13. Do not introduce infrastructure such as Kafka, Redis, Kubernetes, etc. before it is justified by an actual requirement.
14. Every completed phase must be manually testable.
15. Document configuration and setup instructions.
16. Keep Windows development compatibility.
17. Prefer Docker for reproducible infrastructure where useful.
18. Optimize only after measuring performance.

---

## 21. Definition of Done

A phase is complete only when:

- implementation exists
- application starts successfully
- required tests pass
- manual verification succeeds
- errors are handled
- configuration is documented
- no known critical regression exists
- the next phase can build on it

---

## 22. MVP Priority

Priority order:

P0 — Camera ingestion
P0 — Vehicle detection
P0 — ANPR
P0 — Detection storage
P0 — Cross-camera vehicle search
P0 — Movement history
P0 — Watchlist matching
P0 — Alerts

P1 — GIS
P1 — Live dashboard
P1 — Camera health

P2 — Advanced analytics
P2 — Large-scale optimization
P2 — Additional intelligence features