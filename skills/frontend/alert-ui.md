# Alert UI Skill

## Purpose

Provide clear handling of operational alerts.

---

## Alert List

Display:

- severity
- timestamp
- plate
- camera
- rule
- status

---

## Alert Detail

Display:

- alert
- triggering event
- plate
- camera
- timestamp
- confidence
- evidence

---

## Lifecycle

Support:

NEW
ACKNOWLEDGED
RESOLVED
DISMISSED

according to backend capabilities.

---

## Actions

Only authorized users should see:

- acknowledge
- resolve
- dismiss

---

## Confirmation

Destructive or consequential actions should require appropriate confirmation.

---

## No Client-Side Alert Creation

The backend remains responsible for determining whether an alert exists.

Frontend only displays and manages authorized state transitions.