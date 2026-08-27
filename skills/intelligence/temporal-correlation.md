# Temporal Correlation Skill

## Purpose

Associate observations using time.

---

## Example

Camera 6:

10:15:01
GJ01AB1234

Camera 13:

10:15:08
GJ01AB1234

These observations may represent a vehicle movement.

---

## Requirements

Correlation should consider:

- plate number
- timestamp
- camera
- camera topology where available
- confidence
- observation sequence

---

## Time Window

Use configurable correlation windows.

Do not hard-code one universal value.

---

## Clock

Use normalized timestamps.

Be aware of:

- camera clock differences
- stream PTS
- application clock
- timezone

---

## Ordering

Events should be ordered using source timestamps whenever possible.

---

## Invalid Time

Handle:

- missing timestamp
- timestamp reset
- duplicate timestamp
- clock drift

---

## No Automatic Suspicion

A movement pattern is not automatically suspicious.

Correlation should produce facts.

Later rules determine whether a fact is suspicious.