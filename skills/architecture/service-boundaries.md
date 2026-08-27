# Service Boundaries Skill

## Purpose

Define clear boundaries between Sentinel platform components.

---

## Initial Components

Phase 0 contains:

Frontend
Backend
Database
Infrastructure
Docker

Later phases will introduce:

Stream Manager
AI Worker
ANPR
Event Processing
Watchlist
GIS
Alert Engine

---

## Frontend Boundary

Frontend communicates with backend through defined APIs.

Frontend must not:

- connect directly to PostgreSQL
- access database credentials
- contain backend business logic
- directly access protected infrastructure

---

## Backend Boundary

Backend owns:

- API endpoints
- authentication later
- business logic
- database interaction
- orchestration

Backend must not place large AI inference loops inside HTTP request handlers.

---

## Database Boundary

Database is accessed through the backend/repository layer.

Do not allow frontend access to PostgreSQL.

---

## Future AI Boundary

Future AI processing should be independently replaceable.

Conceptually:

Stream
 ↓
AI Worker
 ↓
Domain Event
 ↓
Backend/Event System

The backend should consume normalized domain events rather than depending on raw model output.

---

## Future Stream Boundary

Stream processing should be separated from:

- frontend
- HTTP request handling
- database-specific code

---

## Future ANPR Boundary

ANPR should consume vehicle/track information and produce normalized plate observations.

It should not directly implement:

- watchlist logic
- alert logic
- GIS logic

---

## Rule

Do not allow one subsystem to absorb responsibilities belonging to another subsystem.

---

## Phase 0

Only establish boundaries.

Do not implement future services prematurely.