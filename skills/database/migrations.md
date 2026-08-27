# Database Migration Skill

## Purpose

Manage database schema changes safely and reproducibly.

---

## Migration Principle

Database schema must be version controlled.

Do not depend on manually created tables.

---

## Workflow

Schema Change
    ↓
Migration
    ↓
Migration Test
    ↓
Application

---

## Fresh Database

A new developer should be able to:

1. Start PostgreSQL/PostGIS.
2. Run migrations.
3. Start the backend.
4. Run tests.

without manually creating database objects.

---

## Migration Requirements

Migrations must be:

- deterministic
- version controlled
- reproducible
- safe

---

## Existing Data

Do not destroy existing data automatically.

Avoid destructive migrations unless explicitly required and documented.

---

## Naming

Use clear migration names describing the change.

Example:

001_initial_database_setup

---

## Testing

Test migrations against a clean database.

Verify:

- migrations apply successfully
- application can connect
- rollback behavior where supported
- repeated execution does not corrupt state

---

## Phase 0

Establish the migration framework.

Do not create the complete production schema yet.