# ANPR Confidence Skill

## Purpose

Prevent unreliable OCR output from being treated as authoritative.

---

## Independent Confidence Signals

Maintain separately:

1. Vehicle detection confidence
2. Plate detection confidence
3. OCR confidence
4. Track confidence
5. Plate-format validity
6. Track-plate association confidence

---

## Do Not Hide Signals

Do not immediately collapse all signals into one number unless a defined scoring methodology exists.

---

## Observation Quality

An ANPR observation may be:

HIGH
MEDIUM
LOW
REJECTED

based on configurable criteria.

---

## Example

Vehicle confidence:
0.94

Plate detection:
0.91

OCR:
0.62

Format:
valid

The overall observation should still be treated cautiously because OCR confidence is low.

---

## Temporal Confirmation

Multiple observations of the same plate on the same track can increase reliability.

Example:

Observation 1:
GJ01AB123?

Observation 2:
GJ01AB1234

Observation 3:
GJ01AB1234

The repeated consistent result is stronger evidence.

Do not simply average text strings.

---

## Rejection

Reject or mark low-confidence results when:

- OCR text is empty
- impossible characters dominate
- plate region is invalid
- confidence is below configured threshold
- association is ambiguous

Do not fabricate missing characters.

---

## Testing

Test confidence thresholds and borderline cases.