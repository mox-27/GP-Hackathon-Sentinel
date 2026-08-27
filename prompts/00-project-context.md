# Phase 0 — Project Foundation

## Role

You are the lead software engineer responsible for establishing the foundation of the **Sentinel Gujarat Police CCTV Intelligence Platform**.

Before doing anything, read and follow:

* `SPEC.md`
* `AI_RULES.md`
* `DEVELOPMENT_PLAN.md`
* all currently available relevant skills under `skills/architecture/`, `skills/backend/`, `skills/database/`, `skills/devops/`, and `skills/testing/`

The repository may be empty or partially initialized. Inspect the existing repository before creating or modifying anything.

---

# 1. Objective

Establish a clean, reproducible development foundation for the Sentinel platform.

At the end of this phase:

```text
Developer
    ↓
Clone Repository
    ↓
Configure Environment
    ↓
Start Docker Infrastructure
    ↓
Start Backend
    ↓
Start Frontend
    ↓
Run Tests
    ↓
Working Development Environment
```

Do NOT implement Sentinel camera ingestion, RTSP processing, AI detection, ANPR, GIS, watchlists, alerts, or advanced infrastructure in this phase.

---

# 2. Technology Baseline

Use the technology choices defined in `SPEC.md`.

The initial baseline is:

### Backend

* Python
* FastAPI
* Pydantic
* pytest

### Database

* PostgreSQL
* PostGIS

### Frontend

* React
* Vite
* TypeScript

### Infrastructure

* Docker
* Docker Compose

### Development Environment

The primary development machine is Windows.

The setup must remain compatible with:

* Windows
* Docker Desktop
* optional WSL2

Do not require Linux-only commands for the core development workflow.

---

# 3. Repository Structure

Establish the following structure where appropriate:

```text
sentinel/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   └── Dockerfile
│
├── database/
│   └── migrations/
│
├── docker/
│   └── postgres/
│
├── docs/
│   └── adr/
│
├── skills/
│
├── prompts/
│
├── SPEC.md
├── AI_RULES.md
├── DEVELOPMENT_PLAN.md
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

Do not create empty folders merely for appearance.

If a folder is not yet required, do not add unnecessary files.

---

# 4. Backend Foundation

Create a minimal FastAPI application.

Required endpoint:

```text
GET /health
```

Expected response:

```json
{
  "status": "ok"
}
```

The endpoint must actually execute successfully.

Do not create camera, AI, ANPR, watchlist, or GIS endpoints yet.

---

# 5. Backend Architecture

Keep the backend modular.

Use a structure that separates:

```text
API
 ↓
Services
 ↓
Repositories
 ↓
Database
```

Do not put business logic directly into FastAPI route handlers.

Do not over-engineer the architecture.

Only create abstractions that are currently useful.

---

# 6. Configuration

Create centralized application configuration.

Configuration must support environment variables.

At minimum prepare configuration for:

```text
APP_NAME
APP_ENV
APP_HOST
APP_PORT

DATABASE_URL

SENTINEL_API_BASE_URL
```

Do not hard-code:

* database credentials
* Sentinel credentials
* API keys
* secrets

Create:

```text
.env.example
```

with safe development placeholders.

Never commit `.env`.

---

# 7. Database

Configure PostgreSQL with PostGIS using Docker Compose.

The initial database must:

* start successfully
* persist data through a Docker volume
* be reachable by the backend
* have PostGIS available

Do NOT implement the complete Sentinel database schema yet.

At this phase, only establish database connectivity and the migration mechanism.

---

# 8. Database Migration System

Choose a migration system appropriate for the selected backend stack.

Configure it so that:

```text
Fresh Database
    ↓
Run Migrations
    ↓
Application Can Connect
```

Do not manually modify database tables as part of the application setup.

Do not create production-destructive migration behavior.

---

# 9. Docker Compose

Create a development `docker-compose.yml`.

Initially, Docker should provide:

```text
PostgreSQL + PostGIS
```

Do not introduce:

* Kafka
* Redis
* RabbitMQ
* Kubernetes
* Elasticsearch
* MinIO
* Prometheus
* Grafana

unless an existing repository requirement explicitly requires them.

The purpose of Docker in this phase is reproducible infrastructure, not maximum containerization.

---

# 10. Frontend Foundation

Create a minimal React + Vite + TypeScript application.

The frontend must be able to start successfully.

Create only a basic development screen showing:

```text
Sentinel
Gujarat Police CCTV Intelligence Platform

Backend Status: Connected
```

The frontend should obtain backend health status from:

```text
GET /health
```

Do not create the complete police dashboard.

Do not create maps, camera grids, alerts, vehicle search, or AI screens yet.

---

# 11. CORS

Configure development CORS sufficiently for:

```text
React frontend
        ↓
FastAPI backend
```

Do not use unrestricted production CORS configuration.

Development configuration may be permissive but must be clearly separated from production configuration.

---

# 12. Logging

Establish structured application logging.

Logs should provide enough information to diagnose:

* application startup
* shutdown
* database connection
* API requests where appropriate
* unexpected errors

Do not log:

* passwords
* API keys
* tokens
* sensitive credentials
* complete RTSP URLs if they contain credentials

---

# 13. Error Handling

Implement basic backend exception handling.

The API must not expose:

* Python stack traces
* database credentials
* internal secrets

to clients.

Return appropriate HTTP status codes.

Do not create an elaborate error framework unless required.

---

# 14. Testing

Set up pytest.

At minimum create tests for:

### Backend

* application starts
* `/health` returns HTTP 200
* `/health` returns expected response
* configuration loads successfully

### Database

* database connection can be established
* PostGIS is available

### Frontend

Verify that the frontend builds successfully.

Do not claim tests pass unless you actually run them.

---

# 15. Development Commands

Document simple Windows-compatible commands in `README.md`.

The intended workflow should be approximately:

```text
1. Clone repository

2. Create/configure .env

3. Start infrastructure

docker compose up -d

4. Start backend

5. Start frontend

6. Run tests
```

Use the actual commands appropriate to the implementation.

---

# 16. Git

Create a suitable `.gitignore`.

At minimum exclude:

```text
.env
__pycache__/
.pytest_cache/
.venv/
node_modules/
dist/
build/
*.pyc
IDE/editor temporary files
local database data
model weights if appropriate
large generated files
```

Do not commit secrets.

Do not commit generated dependency directories.

---

# 17. Documentation

Create/update:

```text
README.md
```

It must explain:

1. Project purpose
2. Prerequisites
3. Environment setup
4. Docker setup
5. Backend setup
6. Frontend setup
7. Running tests
8. Health-check verification
9. Project structure
10. Current development phase

Clearly state:

```text
Current Phase: Phase 0 — Project Foundation
```

---

# 18. Architecture Decision Record

Create the first ADR:

```text
docs/adr/ADR-001-development-environment.md
```

Document the decision to:

* develop primarily on Windows
* use Docker for infrastructure
* initially run PostgreSQL/PostGIS in Docker
* keep application/AI development flexible during early development
* avoid unnecessary distributed infrastructure during MVP development

Do not invent requirements that are not in the specification.

---

# 19. Important Constraints

Follow these strictly.

### Do NOT

* implement `/api/ingest`
* connect to Sentinel cameras
* open RTSP streams
* implement FFmpeg processing
* implement GStreamer processing
* implement YOLO
* implement vehicle detection
* implement object tracking
* implement ANPR
* implement OCR
* implement watchlists
* implement alerts
* implement GIS
* implement cross-camera correlation
* introduce Kafka
* introduce Redis
* introduce Kubernetes
* build the final dashboard

Those belong to later phases.

---

# 20. Implementation Process

Follow this exact process.

### Step 1 — Inspect

Inspect the entire existing repository.

Identify:

* existing files
* existing frameworks
* existing dependencies
* existing configuration
* existing Docker files
* existing tests

Do not overwrite existing working code blindly.

### Step 2 — Plan

Provide a concise implementation plan.

Identify any conflicts between the existing repository and the specification.

Do not silently resolve major architectural conflicts.

### Step 3 — Implement

Implement only Phase 0.

### Step 4 — Test

Run:

* backend tests
* database connectivity tests
* frontend build
* Docker startup verification

### Step 5 — Fix

Fix actual errors discovered during testing.

Do not hide errors or mark them as successful.

### Step 6 — Verify

Verify:

```text
Docker PostgreSQL/PostGIS
        ↓
Database connection
        ↓
FastAPI
        ↓
/health
        ↓
React
        ↓
Backend health status
```

### Step 7 — Document

Update README and ADR.

---

# 21. Definition of Done

Phase 0 is complete only when all of the following are true:

* [ ] Repository has a clean project structure.
* [ ] Backend starts successfully.
* [ ] FastAPI `/health` works.
* [ ] PostgreSQL starts through Docker.
* [ ] PostGIS is available.
* [ ] Backend can connect to the database.
* [ ] Database migration mechanism is configured.
* [ ] Frontend starts successfully.
* [ ] Frontend can communicate with backend.
* [ ] Backend tests pass.
* [ ] Frontend builds successfully.
* [ ] `.env.example` exists.
* [ ] Secrets are excluded from Git.
* [ ] Docker volumes persist database data.
* [ ] README contains setup instructions.
* [ ] ADR-001 documents the development-environment decision.
* [ ] No Phase 1+ functionality has been prematurely implemented.

---

# 22. Final Response Required

After completing the implementation, respond with exactly these sections:

## Implemented

Summarize what was actually implemented.

## Files Created/Modified

List every relevant file.

## Commands

Show the commands required to start the project.

## Tests

List every test/build/check that was actually executed and its result.

## Verification

Explain how the working foundation was verified.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 1 — Sentinel Camera Discovery**

Do not implement Phase 1 until explicitly instructed.
