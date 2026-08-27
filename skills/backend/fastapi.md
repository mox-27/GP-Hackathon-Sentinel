# FastAPI Skill

## Purpose

Define standards for the Sentinel FastAPI backend.

---

## Application Structure

Prefer:

backend/
└── app/
    ├── api/
    ├── core/
    ├── models/
    ├── schemas/
    ├── services/
    ├── repositories/
    └── main.py

Tests should be separated under:

backend/tests/

---

## API Layer

API routes are responsible for:

- receiving requests
- validating input
- calling services
- returning responses

Do not put substantial business logic in route functions.

---

## Service Layer

Services contain application/business logic.

Example:

API
 ↓
CameraService
 ↓
CameraRepository

Future example:

API
 ↓
VehicleService
 ↓
DetectionRepository

---

## Schema Validation

Use Pydantic models for:

- request validation
- response schemas
- configuration where appropriate

Do not blindly accept arbitrary JSON structures.

---

## Health Endpoint

Phase 0 must provide:

GET /health

Expected successful response:

{
    "status": "ok"
}

---

## Configuration

Do not hard-code:

- database URLs
- credentials
- Sentinel URLs
- secrets

Use environment-based configuration.

---

## CORS

Configure development CORS for the React frontend.

Do not use unrestricted wildcard CORS as a production configuration.

---

## API Errors

Return appropriate HTTP status codes.

Do not expose:

- stack traces
- database credentials
- internal secrets

---

## Testing

Use pytest.

At minimum test:

- application startup
- health endpoint
- configuration
- expected error behavior

---

## Phase 0 Restrictions

Do not implement:

- Sentinel API integration
- RTSP
- AI
- ANPR
- GIS
- watchlists