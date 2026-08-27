# Confidence Fusion Skill

## Purpose

Combine evidence without hiding the underlying confidence signals.

---

## Inputs

Potential signals:

- vehicle detection confidence
- track confidence
- plate detection confidence
- OCR confidence
- temporal consistency
- camera consistency

---

## Rule

Never replace original confidence values.

Store them individually.

---

## Derived Confidence

A derived confidence score may be calculated only if its methodology is documented.

Example:

overall_confidence

must have a documented formula.

---

## Temporal Evidence

Repeated consistent plate observations may strengthen confidence.

Example:

Observation 1:
GJ01AB1234 — 0.75

Observation 2:
GJ01AB1234 — 0.88

Observation 3:
GJ01AB1234 — 0.91

This provides stronger evidence than one isolated observation.

---

## Contradictory Evidence

Example:

GJ01AB1234
GJ01AB1284
GJ01AB1234

Do not simply discard the contradiction.

Record it as uncertainty.

---

## No False Certainty

Confidence must not become 100% merely because multiple observations agree.
