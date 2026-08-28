# Frontend Security Skill

## Purpose

Prevent the dashboard from becoming a security boundary bypass.

---

## Rule

Frontend authorization is not sufficient.

The backend must enforce authorization.

---

## Credentials

Never store sensitive credentials in:

- localStorage
- URLs
- frontend source code

unless explicitly justified by the authentication architecture.

---

## RTSP

Never expose RTSP credentials to the browser.

---

## API

Use authenticated backend APIs.

---

## Role-Based UI

The frontend may hide unavailable actions.

However, backend authorization must still reject unauthorized requests.

---

## XSS

Sanitize/escape user-controlled values.

This is especially important for:

- plate descriptions
- watchlist names
- alert messages
- investigation notes

---

## Sensitive Data

Do not unnecessarily retain sensitive investigation data in browser storage.

---

## Logout

Clear authentication state correctly.
