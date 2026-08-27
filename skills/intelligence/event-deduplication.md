# Event Deduplication Skill

## Purpose

Prevent repeated AI observations from producing unnecessary duplicate intelligence events.

---

## Problem

ANPR may recognize the same vehicle repeatedly:

Frame 1 → GJ01AB1234
Frame 2 → GJ01AB1234
Frame 3 → GJ01AB1234

These may represent one vehicle observation rather than three independent events.

---

## Deduplication

Use relevant fields such as:

- camera_id
- track_id
- plate
- timestamp window
- event type

---

## Track Scope

Prefer track-level deduplication where appropriate.

---

## Time Window

Deduplication windows must be configurable.

---

## Do Not Delete Evidence

Deduplication of events must not destroy useful underlying observations if those observations are required for auditing or confidence aggregation.

---

## Idempotency

Repeated processing of the same input should not generate unlimited duplicate events.

---

## Distributed Processing

If the system later becomes distributed, deduplication must remain safe under concurrent processing.

Do not prematurely introduce distributed infrastructure in Phase 6.