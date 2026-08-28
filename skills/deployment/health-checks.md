# Health Check Skill

## Purpose

Expose operational health information.

---

## Health Levels

Liveness:

Is the process running?

Readiness:

Can the service accept work?

---

## API

Possible:

GET /health
GET /ready

Follow existing architecture.

---

## AI

Report:

- model loaded
- device
- inference availability

---

## Database

Report:

database connectivity

Do not expose credentials.

---

## Streaming

Report:

- active workers
- failed workers
- reconnecting workers

---

## Aggregate Health

One camera failure must not automatically make the entire platform unavailable.

---

## Kubernetes

Do not add Kubernetes simply to use health probes.

The health endpoints are useful independently.