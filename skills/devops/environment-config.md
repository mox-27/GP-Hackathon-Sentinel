# Environment Configuration Skill

## Purpose

Provide safe and predictable configuration across development environments.

---

## Configuration Principle

Application behavior that differs between environments should be configurable.

Use environment variables rather than modifying source code.

---

## Required Initial Variables

Prepare configuration for:

APP_NAME
APP_ENV
APP_HOST
APP_PORT

DATABASE_URL

SENTINEL_API_BASE_URL

Sentinel integration itself is not implemented during Phase 0.

---

## Environment File

Provide:

.env.example

Do not commit:

.env

---

## Secrets

Never commit:

- passwords
- API keys
- access tokens
- database credentials
- private certificates

---

## Defaults

Safe development defaults may be provided where appropriate.

Do not provide insecure production defaults.

---

## Validation

Application startup should fail clearly when a required configuration value is missing or invalid.

Do not silently use an incorrect fallback.

---

## Configuration Separation

Keep configuration centralized.

Do not scatter:

os.getenv(...)

throughout the application.

Use a central configuration mechanism.

---

## Docker

Docker Compose may consume environment variables.

Avoid embedding secrets directly in compose files.

---

## Phase 0

Only establish configuration infrastructure.

Do not implement Sentinel integration.