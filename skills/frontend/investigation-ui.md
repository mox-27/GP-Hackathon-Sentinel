# Investigation UI Skill

## Purpose

Provide investigators with a practical vehicle investigation workflow.

---

## Primary Workflow

Search Plate
    ↓
Results
    ↓
Vehicle Timeline
    ↓
Camera Observations
    ↓
Evidence

---

## Search

Primary input:

License plate

Optional filters:

- date/time
- camera
- event type
- confidence

---

## Results

Each result should show:

- plate
- timestamp
- camera
- location
- confidence
- event type

---

## Timeline

Display observations chronologically.

Example:

10:15:01
Camera 6
GJ01AB1234

10:15:08
Camera 13
GJ01AB1234

10:16:42
Camera 26
GJ01AB1234

---

## Timeline Uncertainty

Do not hide:

- low confidence
- missing data
- uncertain correlations

---

## Event Details

Selecting an event should provide:

- event information
- camera
- timestamp
- track
- ANPR result
- evidence reference

---

## Evidence

Allow authorized users to view available evidence.

Do not expose unauthorized evidence.

---

## Export

Only implement export if required by the specification.

If implemented, record export activity where required.