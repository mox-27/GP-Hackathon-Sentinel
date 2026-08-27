# Testing Strategy Skill

## Purpose

Establish the testing foundation for Sentinel.

---

## Testing Levels

Use:

1. Unit tests
2. Integration tests
3. End-to-end tests later

Do not create expensive end-to-end tests for every small function.

---

## Phase 0 Testing

At minimum test:

### Backend

- application starts
- /health returns 200
- /health response is correct
- configuration loads
- invalid configuration fails appropriately

### Database

- database connection works
- PostgreSQL is reachable
- PostGIS extension is available

### Frontend

- production/development build succeeds
- frontend can communicate with backend health endpoint

### Docker

- PostgreSQL container starts
- database remains persistent after container restart

---

## Unit Tests

Unit tests should be:

- deterministic
- fast
- isolated

Avoid requiring external services unless testing integration.

---

## Integration Tests

Integration tests may use:

- Docker PostgreSQL
- test database
- application test client

Clean test state appropriately.

---

## Test Naming

Test names should describe behavior.

Good:

test_health_endpoint_returns_ok

Bad:

test_1

---

## Failure

A test failure must be investigated.

Do not:

- skip failing tests without justification
- mark failures as expected
- remove tests simply because they fail

---

## Coverage

Do not chase an arbitrary coverage percentage.

Prioritize meaningful behavior and critical business logic.

---

## Future AI Testing

Later phases will require:

- model tests
- detection tests
- ANPR tests
- stream tests
- performance tests

Do not implement those in Phase 0.

---

## Definition of Done

Phase 0 is complete only when the documented tests have actually been executed and pass.