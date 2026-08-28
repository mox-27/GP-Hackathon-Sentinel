# Investigation Access Control Skill

## Purpose

Protect investigation data and operational functions.

---

## Roles

The initial system may define roles such as:

ADMIN
OPERATOR
INVESTIGATOR
VIEWER

Use only roles required by the project specification.

---

## Permissions

Separate permissions for:

- camera viewing
- event search
- watchlist management
- alert management
- evidence access
- administration

---

## Principle

Users should receive the minimum permissions required for their role.

---

## Authentication

All protected investigation APIs require authentication.

---

## Authorization

Authentication:

Who are you?

Authorization:

What are you allowed to access?

Do not treat authentication as authorization.

---

## Audit

Record sensitive actions:

- search where required by policy
- watchlist creation
- watchlist modification
- alert acknowledgement
- evidence access
- administrative changes

Follow the project's privacy/security requirements.

---

## Secrets

Never expose:

- passwords
- tokens
- database credentials
- API secrets
