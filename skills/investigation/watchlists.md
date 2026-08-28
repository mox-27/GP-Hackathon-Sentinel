# Watchlist Skill

## Purpose

Allow authorized users to define plates that should trigger defined monitoring rules.

---

## Watchlist

A watchlist contains:

- watchlist_id
- name
- description
- status
- created_by
- created_at
- updated_at

---

## Watchlist Entry

Each entry may contain:

- entry_id
- watchlist_id
- normalized_plate
- description
- status
- created_at
- updated_at

---

## Exact Matching

Initial matching should use normalized plate equality.

Example:

GJ01AB1234

matches:

GJ01AB1234

---

## Normalization

Watchlist plates must use the same normalization rules as ANPR.

---

## Status

Support:

ACTIVE
INACTIVE

Inactive entries must not trigger alerts.

---

## Auditability

Changes should be auditable:

- who created entry
- who modified entry
- when
- what changed

---

## Authorization

Only authorized users should create or modify watchlists.

---

## No Automatic Classification

A watchlist match does not automatically mean:

- stolen
- dangerous
- criminal
- suspicious

The watchlist itself must define the intended operational meaning.

---

## Privacy

Only retain data required by the platform's documented requirements.
