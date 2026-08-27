# ADR 001: Development Environment

**Date**: 2026-08-27

## Status
Accepted

## Context
We are establishing the foundational development environment for the **Sentinel Gujarat Police CCTV Intelligence Platform**. The project will integrate heterogeneous CCTV streams and perform computationally heavy tasks like video analytics, AI detection, ANPR, and cross-camera correlation. We need an initial setup that is reproducible, scalable, and easy to run on the target OS (Windows) while providing necessary external tools like PostgreSQL + PostGIS.

## Decisions

1. **Primary Development Machine:**
   We will develop primarily on **Windows**, with Docker Desktop being a requirement. This matches the target environment.

2. **Infrastructure Management:**
   We will use **Docker and Docker Compose** for local reproducible infrastructure. In Phase 0, we only containerize PostgreSQL with PostGIS, leaving the backend and frontend components uncontainerized to maximize development flexibility and avoid unnecessary overhead during MVP development.

3. **Database:**
   We selected **PostgreSQL** paired with **PostGIS** to handle geographic logic natively (which will be crucial for GIS, camera locations, and alert visualization).

4. **Architecture Philosophy:**
   We will avoid unnecessary distributed infrastructure like Kafka, Redis, or Kubernetes during the early MVP development stages. The architecture will stay monolithic initially but be structured cleanly to allow independent scaling or refactoring later.

## Consequences
- Development teams must have Docker Desktop installed.
- Adding dependencies or services requires modifying `docker-compose.yml`.
- The application/AI logic remains fast to iterate on since it runs natively on Windows rather than inside containers.
