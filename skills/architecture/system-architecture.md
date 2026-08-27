# System Architecture Skill

## Purpose

Define the architectural principles for the Sentinel Gujarat Police CCTV Intelligence Platform.

This skill is used during project foundation and later development phases.

---

## Core Principle

The system must be modular, maintainable, testable, and scalable.

Use clear separation between:

- Frontend
- Backend API
- Domain/business logic
- Database
- AI processing
- Stream processing
- Infrastructure

Do not tightly couple unrelated components.

---

## Initial Architecture

The initial development architecture is:

Frontend
    ↓
Backend API
    ↓
Services
    ↓
Repositories
    ↓
PostgreSQL/PostGIS

AI and streaming components will be introduced in later phases.

---

## Architectural Layers

### Presentation Layer

Responsible for:

- HTTP APIs
- request validation
- response formatting

Do not place business logic here.

### Service Layer

Responsible for:

- business logic
- orchestration
- domain operations

### Repository Layer

Responsible for:

- database access
- queries
- persistence

### Infrastructure Layer

Responsible for:

- database connection
- external services
- configuration
- infrastructure adapters

---

## Dependency Direction

Prefer:

API
 ↓
Services
 ↓
Repositories
 ↓
Database

Avoid reverse dependencies.

Business logic should not depend directly on HTTP framework details.

---

## Modularity

Each major subsystem should have a clear boundary.

Future subsystems include:

- Sentinel integration
- stream ingestion
- AI detection
- ANPR
- event processing
- watchlists
- GIS
- alerts

Do not implement future subsystems during Phase 0.

---

## Scalability Principle

Design interfaces so future processing can be separated into independent workers/services.

Do not prematurely implement distributed infrastructure.

Scalability must be achieved through measured engineering decisions rather than unnecessary technologies.

---

## Configuration

Environment-specific values must not be hard-coded.

Use configuration/environment variables.

---

## Observability

Services should provide:

- health status
- useful logs
- meaningful errors

---

## Security

Security-sensitive configuration must remain outside source code.

Never commit:

- passwords
- API keys
- access tokens
- private credentials

---

## Development Principle

Prefer simple working architecture over unnecessary abstraction.

Every abstraction must have a clear purpose.

---

## Phase 0 Boundary

Phase 0 establishes:

- repository structure
- backend foundation
- database foundation
- frontend foundation
- Docker infrastructure
- testing foundation

It does NOT implement:

- CCTV
- RTSP
- AI
- ANPR
- GIS
- watchlists
- alerts