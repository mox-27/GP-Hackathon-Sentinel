# Deployment Security Skill

## Purpose

Secure the deployable Sentinel platform.

---

## Secrets

Never commit:

- passwords
- API keys
- RTSP credentials
- database credentials
- JWT secrets

---

## Network

Restrict:

- database access
- internal services
- administrative endpoints

---

## HTTPS

Production APIs should use HTTPS where applicable.

---

## Authentication

All protected APIs require authentication.

---

## Authorization

Enforce permissions server-side.

---

## Containers

Do not run containers with unnecessary privileges.

---

## Dependencies

Pin and regularly review dependencies.

---

## Logs

Do not log:

- passwords
- tokens
- RTSP credentials

---

## Evidence

Protect stored evidence from unauthorized access.

---

## Configuration

Production configuration must not use development defaults.