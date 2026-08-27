# Docker Development Skill

## Purpose

Use Docker to provide reproducible development infrastructure.

---

## Phase 0 Docker Strategy

Initially use Docker for:

- PostgreSQL
- PostGIS

Do not containerize every component immediately.

---

## Initial Architecture

Windows Host
    │
    ├── Backend development
    ├── Frontend development
    └── AI development later
            │
            ▼
      Docker Desktop
            │
            ▼
    PostgreSQL + PostGIS

---

## Docker Compose

Use Docker Compose for local infrastructure.

The database must:

- start predictably
- expose the required development port
- persist data using a volume
- be reachable by the backend

---

## Volumes

Use persistent Docker volumes for database data.

Do not store database files directly inside the source repository.

---

## Environment

Do not hard-code secrets in:

- Dockerfiles
- docker-compose files
- source code

Use environment variables.

---

## Development vs Production

Do not assume development Docker configuration is production-ready.

Development may use:

- local ports
- development credentials
- local volumes

Production requires stronger:

- credentials
- network restrictions
- secrets management
- resource limits
- monitoring

---

## Avoid Premature Infrastructure

Do not introduce:

- Kubernetes
- Kafka
- Redis
- RabbitMQ
- Elasticsearch
- MinIO
- Prometheus
- Grafana

during Phase 0.

Introduce infrastructure only when a demonstrated requirement exists.

---

## Cleanup

Provide documented commands for:

starting services
stopping services
viewing logs
checking status

Do not automatically delete persistent database volumes during normal shutdown.