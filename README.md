# Sentinel — Gujarat Police CCTV Intelligence Platform

## Project Purpose
Sentinel is a unified CCTV intelligence platform designed for the Gujarat Police hackathon. It integrates heterogeneous CCTV streams, performs AI-based video analytics, extracts vehicle/license-plate information, correlates detections, matches against watchlists, and presents actionable intelligence through a GIS-enabled police dashboard.

## Current Phase: Phase 0 — Project Foundation
The current phase establishes the basic architecture, including the backend API, frontend React application, PostgreSQL+PostGIS database using Docker, and automated testing tools. No actual CCTV/AI logic is implemented in this phase.

## Prerequisites
- Docker Desktop (Windows)
- Python 3.10+
- Node.js 18+ (for Frontend)
- Git

## Environment Setup
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd sentinel
   ```
2. Create and configure your environment variables:
   ```bash
   cp .env.example .env
   ```
   *(Update the `.env` file if necessary)*

## Docker Setup
Start the local infrastructure (PostgreSQL + PostGIS):
```bash
docker compose up -d
```

## Backend Setup
1. Navigate to the `backend/` directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the backend:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

## Frontend Setup
1. Navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the frontend development server:
   ```bash
   npm run dev
   ```

## Running Tests
Ensure you are in the `backend/` directory and your virtual environment is active:
```bash
pytest
```

## Health-check Verification
- **Backend Health Endpoint:** Navigate to `http://localhost:8000/health`. You should see `{"status": "ok"}`.
- **Frontend Status:** Navigate to the frontend dev server URL (e.g., `http://localhost:5173/`). You should see a "Backend Status: Connected" message.

## Project Structure
- `backend/`: FastAPI backend and services.
- `frontend/`: React + Vite frontend application.
- `database/`: Database migration scripts.
- `docs/`: Architecture Decision Records (ADRs) and documentation.
