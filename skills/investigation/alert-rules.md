# Alert Rules Skill

## Purpose

Define deterministic rules that convert intelligence events into alerts.

---

## Flow

Intelligence Event
    ↓
Rule Evaluation
    ↓
Match?
 ┌──┴──┐
NO    YES
│      │
END    ▼
     Alert

---

## Initial Rule

A simple initial rule:

PLATE_RECOGNIZED
+
ACTIVE WATCHLIST MATCH
=
WATCHLIST_MATCH

---

## Rule Definition

A rule should contain:

- rule_id
- name
- type
- status
- configuration
- created_by
- created_at

---

## Enabled State

Only enabled rules execute.

---

## Determinism

Rules should produce reproducible results.

Given:

same event
+
same rule configuration

the result should be the same.

---

## Confidence

A watchlist match should consider configured ANPR confidence requirements.

Do not alert on extremely unreliable OCR unless explicitly configured.

---

## Duplicate Alerts

Repeated observations of the same tracked vehicle should not generate unlimited identical alerts.

Use deduplication.

---

## Alert Severity

Severity must come from explicit rule configuration.

Do not infer severity from plate matching alone.

---

## No Predictive Logic

Do not implement:

- behavioral prediction
- risk scoring
- predictive policing
- automated suspicion scoring
