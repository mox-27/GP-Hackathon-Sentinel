# Backend Error Handling Skill

## Purpose

Provide predictable and secure error handling.

---

## Principles

Errors should be:

- explicit
- logged appropriately
- safe for clients
- actionable for developers

---

## HTTP Errors

Use appropriate status codes.

Examples:

400
Bad request

401
Unauthorized

403
Forbidden

404
Resource not found

409
Conflict

422
Validation error

500
Unexpected server error

---

## Client Response

Do not expose internal implementation details.

Bad:

{
    "error": "PostgreSQL password abc123..."
}

Good:

{
    "error": "Database service unavailable"
}

---

## Logging

Log internal details needed for debugging.

Do not log:

- passwords
- API tokens
- secrets
- sensitive credentials

---

## Exception Handling

Do not silently catch exceptions.

Bad:

try:
    ...
except:
    pass

Instead:

- handle expected exceptions
- log unexpected exceptions
- return safe client responses

---

## Database Errors

Database failures must not expose raw database errors to API clients.

Translate them into appropriate application-level errors.

---

## External Service Errors

Future external integrations should distinguish:

- timeout
- unavailable service
- invalid response
- authentication failure

Do not treat all failures as successful responses.

---

## Phase 0

Implement only the basic backend error-handling foundation.

Do not build elaborate error frameworks unless required.