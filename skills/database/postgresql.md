# PostgreSQL Skill

## Purpose

Define database practices for Sentinel.

---

## Database

Use:

PostgreSQL

Spatial capability:

PostGIS

PostGIS will become important for camera locations and GIS functionality in later phases.

---

## Initial Phase

Phase 0 only establishes:

- PostgreSQL
- PostGIS
- database connection
- migration mechanism

Do not implement the complete Sentinel schema yet.

---

## Data Access

Application code should access the database through a repository/data-access layer.

Do not scatter raw SQL throughout API routes.

---

## Schema Design

Use:

- primary keys
- foreign keys
- constraints
- appropriate data types
- indexes where justified

Avoid premature schema complexity.

---

## Identifiers

Use stable identifiers for domain entities.

Future Sentinel camera identifiers will originate from Sentinel.

Do not design Phase 0 around hard-coded camera IDs.

---

## Timestamps

Use timezone-aware timestamp handling for events and operational data.

Do not rely on local machine time without considering timezone.

---

## Transactions

Use transactions for operations that require atomicity.

Do not leave partial database updates after failed operations.

---

## Connection Management

Use a managed connection pool appropriate for the chosen database library/framework.

Do not create a new unmanaged database connection for every request.

---

## Security

Database credentials must come from environment configuration.

Never commit credentials to Git.

---

## Phase 0 Restrictions

Do not implement:

- camera tables
- detection tables
- ANPR tables
- watchlist tables
- alert tables

unless explicitly required by the Phase 0 implementation.