# Alert Delivery Skill

## Purpose

Deliver generated alerts to authorized consumers.

---

## Alert

An alert should contain:

- alert_id
- rule_id
- event_id
- timestamp
- severity
- status
- message
- source information

---

## Alert Lifecycle

NEW
 ↓
ACKNOWLEDGED
 ↓
RESOLVED

Alternative:

NEW
 ↓
DISMISSED

---

## Delivery

Initial implementation may expose alerts through the API.

Do not immediately introduce:

- SMS
- WhatsApp
- email
- push notifications

unless required.

---

## API

Potential endpoints:

GET /api/alerts
GET /api/alerts/{alert_id}
POST /api/alerts/{alert_id}/acknowledge
POST /api/alerts/{alert_id}/resolve

Follow project API conventions.

---

## Authorization

Only authorized users may:

- view alerts
- acknowledge alerts
- resolve alerts

---

## Audit

Record:

- status change
- user
- timestamp

---

## Reliability

Alert creation should be persisted before delivery is considered successful.

Do not lose an alert merely because a downstream notification mechanism fails.
