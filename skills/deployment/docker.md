# Docker Skill

## Purpose

Containerize deployable components while keeping development practical.

---

## Containers

Potential containers:

- frontend
- backend
- database
- AI worker

Do not containerize everything automatically.

---

## Development

Windows development must remain supported.

Docker Desktop may be used for:

- PostgreSQL
- backend dependencies
- infrastructure

---

## AI GPU

GPU-enabled containers may require:

- NVIDIA Container Toolkit
- compatible NVIDIA drivers
- CUDA-compatible image

Do not make GPU Docker mandatory for CPU development.

---

## Networking

Use service names rather than hard-coded container IP addresses.

---

## Environment

Use:

.env

or the project's environment configuration system.

Do not commit secrets.

---

## Health

Containers should expose appropriate health checks.

---

## Shutdown

Containers must stop processes cleanly.

---

## Image Size

Avoid unnecessarily large images.

Do not include development tools in production images unless required.

---

## Reproducibility

Pin important dependency versions.

Avoid:

latest

for production-critical base images.