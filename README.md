# Sentinel — Gujarat Police CCTV Intelligence Platform

## Project Purpose
Sentinel is a unified, fully decoupled CCTV intelligence platform built for the Gujarat Police hackathon. It ingests heterogeneous RTSP streams, performs highly optimized AI-based video analytics (Vehicle Detection & Tracking), reads license plates using ANPR, correlates multi-camera detections, matches them against watchlists, and presents real-time actionable intelligence through a React dashboard.

## Current Phase: Phase 10 — Final Integration & Demo Ready
The project is complete and ready for the hackathon presentation. All phases (1-10) have been integrated and load-tested. The architecture uses a Singleton Model Registry to efficiently scale up to **10 concurrent streams** on a standard RTX 2050 GPU at a 5 FPS AI sampling rate.

## Architecture
See [ARCHITECTURE.md](ARCHITECTURE.md) for the detailed pipeline flowchart and component breakdown.

## Prerequisites
- Docker Desktop (Windows with WSL2 backend or Native Linux)
- NVIDIA GPU with latest drivers (Highly recommended for Inference)
- Node.js 18+ (for Frontend)

## Quick Start (Dockerized Backend + Local Frontend)

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd sentinel
   ```

2. **Configure Environment:**
   ```bash
   cp .env.example .env
   ```

3. **Start the Database & AI Backend:**
   ```bash
   # This will boot PostgreSQL, PostGIS, and the FastAPI Sentinel Backend
   # The backend container will request `--gpus all`.
   docker compose up -d
   ```

4. **Start the Frontend Dashboard:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## Performance & Scalability (Phase 9 Benchmarks)
- **Model:** `yolov8n.pt` + `yolov8n-plate` + EasyOCR + ByteTrack
- **Hardware:** NVIDIA GeForce RTX 2050 (4GB VRAM)
- **CPU Inference:** ~11.5 FPS
- **GPU Inference:** ~54.3 FPS (4.7x Speedup)
- **Supported Load:** Gracefully handles **10 simultaneous RTSP streams** via decoupled FFmpeg ingest queues, maintaining a stable 5 FPS AI inference heartbeat.

## Hackathon Demo Mode
To ensure a flawless presentation without relying on unstable internet/RTSP streams, Sentinel includes a **Demo Data** fixture.
1. Log in to the Frontend.
2. Navigate to the `Cameras` page (Requires ADMIN permissions).
3. Click the **"🎬 Demo Data"** button.
4. The system will instantly inject a highly reliable looping test stream (`person-bicycle-car-detection.mp4`) and begin generating ANPR events.

## Failure Resilience
The ingest layer (`CameraWorker`) uses exponential backoff if a stream dies. If a camera disconnects, its state becomes `RECONNECTING`, and the rest of the pipeline (and other cameras) remain unaffected.

## Testing
To run the automated backend test suite:
```bash
docker exec sentinel_backend pytest
```

## Security & RBAC
- Passwords are hashed via bcrypt.
- JWT tokens secure all API endpoints.
- UI elements and endpoints are protected by Role-Based Access Control (`ADMIN` vs `OPERATOR`).
