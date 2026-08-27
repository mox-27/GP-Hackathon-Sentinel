# Sentinel Development Plan

## Phase 0 — Foundation

### Goal

Create a clean, reproducible development environment.

### Tasks

- Initialize Git repository
- Create backend
- Create frontend
- Configure Python environment
- Configure environment variables
- Configure logging
- Add health endpoint
- Add basic README
- Add testing framework
- Dockerize the App

### Success Criteria

GET /health returns:

{
  "status": "ok"
}

---

# Phase 1 — Sentinel Camera Discovery

### Goal

Dynamically retrieve cameras from Sentinel.

### Tasks

1. Configure Sentinel API base URL.
2. Implement discovery client.
3. Call `/api/ingest`.
4. Validate response.
5. Convert response into internal camera model.
6. Store cameras.
7. Implement camera listing API.
8. Add refresh mechanism.
9. Handle API failures.

### Success Criteria

The system can retrieve the available cameras without hard-coded camera URLs.

---

# Phase 2 — RTSP Ingestion

### Goal

Connect to real Sentinel RTSP feeds.

### Initial Test Cameras

Camera 6:
- HEVC
- 1920×1080
- 25 FPS

Camera 13:
- H.264
- 1920×1080
- 12.5 FPS

Camera 26:
- HEVC
- 2560×1440
- approximately 13 FPS

### Tasks

- RTSP connection
- TCP transport
- decoder
- frame extraction
- stream metadata probing
- PTS extraction/preservation
- connection timeout
- reconnection
- stream health

### Success Criteria

Each test camera produces continuous decoded frames.

---

# Phase 3 — Stream Manager

### Goal

Manage multiple cameras concurrently.

### Tasks

- camera lifecycle
- worker management
- reconnect logic
- health monitoring
- frame queues
- backpressure
- resource limits
- graceful shutdown

### Success Criteria

Multiple Sentinel cameras can be processed simultaneously without one failed stream terminating others.

---

# Phase 4 — Vehicle Detection

### Goal

Detect vehicles from real camera frames.

### Tasks

- model integration
- preprocessing
- inference
- postprocessing
- bounding boxes
- confidence
- frame sampling
- performance metrics

### Success Criteria

Vehicles are detected on real Sentinel footage.

---

# Phase 5 — ANPR

### Goal

Extract license plates.

### Pipeline

Vehicle
→ Plate Detection
→ Crop
→ OCR
→ Normalization
→ Confidence

### Success Criteria

Known test vehicles can be recognized with acceptable accuracy.

---

# Phase 6 — Event Storage

### Goal

Persist detections.

### Tasks

- database schema
- migrations
- detection repository
- indexes
- evidence references
- timestamps
- spatial data

### Success Criteria

Every valid detection can be queried from PostgreSQL.

---

# Phase 7 — Cross-Camera Correlation

### Goal

Search a vehicle across cameras.

### Tasks

- plate normalization
- duplicate handling
- temporal ordering
- confidence handling
- movement event creation
- vehicle journey API

### Success Criteria

Searching a registration number returns chronological detections across cameras.

---

# Phase 8 — Watchlist Intelligence

### Goal

Correlate detections with watchlists.

### Tasks

- watchlist schema
- matching engine
- confidence thresholds
- alert generation
- severity
- alert lifecycle

### Success Criteria

A watchlisted vehicle generates a real alert when detected.

---

# Phase 9 — GIS

### Goal

Visualize camera locations and vehicle movement.

### Tasks

- camera coordinates
- map
- markers
- route
- detection points
- timestamps
- alert locations

### Success Criteria

A vehicle journey is visible on the map.

---

# Phase 10 — Police Dashboard

### Goal

Create the operational interface.

### Screens

1. Login
2. Dashboard
3. Live cameras
4. Camera details
5. Vehicle search
6. Vehicle journey
7. Alerts
8. Watchlists
9. GIS
10. System health

### Success Criteria

An operator can search for a vehicle and understand its movement and alerts from one interface.

---

# Phase 11 — Security, Scale and Testing

### Tasks

- RBAC
- authentication
- audit logs
- API security
- load testing
- stream concurrency testing
- GPU profiling
- network profiling
- failure testing
- database optimization
- observability

### Success Criteria

The platform is stable enough for the hackathon demonstration.

---

# Phase 12 — Deployment and Demo

### Tasks

- Docker
- deployment configuration
- environment configuration
- startup scripts
- demo dataset
- demo scenario
- architecture diagram
- presentation
- technical documentation

### Final Demo

Camera
→ AI
→ ANPR
→ Database
→ Search
→ Cross-camera journey
→ GIS
→ Watchlist
→ Alert