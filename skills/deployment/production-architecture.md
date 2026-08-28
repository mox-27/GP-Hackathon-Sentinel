# Production Architecture Skill

## Purpose

Prepare the Sentinel platform for reliable deployment.

---

## Architecture

Separate:

1. Frontend
2. API/backend
3. Streaming/AI workers
4. Database
5. Object/evidence storage
6. Monitoring

---

## Principle

Do not turn every component into a microservice.

Start with the simplest architecture that satisfies measured requirements.

---

## Recommended Initial Deployment

Frontend
    ↓
Backend API
    ↓
AI/Stream Workers
    ↓
PostgreSQL
    ↓
Evidence Storage

---

## GPU

AI workloads may run on an NVIDIA GPU where available.

---

## Separation

The streaming/AI workload must not make the API unavailable.

---

## Database

PostgreSQL remains the primary relational database unless measured requirements justify another database.

---

## Evidence

Large images/video must not be stored directly inside relational tables unless explicitly required.

Use object/file storage with database references where appropriate.

---

## Configuration

Use environment-based configuration.

Never hard-code:

- passwords
- tokens
- database URLs
- RTSP credentials
- API keys

---

## Environment Separation

Support:

development
staging
production

Do not use production credentials during development.
