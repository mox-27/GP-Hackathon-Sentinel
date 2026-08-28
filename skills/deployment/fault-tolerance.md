# Fault Tolerance Skill

## Purpose

Ensure isolated component failures do not cascade through the platform.

---

## Failure Domains

Consider:

- camera failure
- decoder failure
- AI failure
- OCR failure
- database failure
- API failure
- GPU failure
- network failure

---

## Principle

Failure should remain within the smallest possible boundary.

---

## Camera

One camera fails:

Other cameras continue.

---

## AI

One inference failure:

Streaming continues.

---

## OCR

One OCR failure:

Vehicle detection/tracking continues.

---

## Database

Temporary database failure:

Do not crash the entire streaming system.

Use appropriate buffering/retry according to requirements.

---

## GPU

GPU failure:

Use configured fallback behavior where supported.

---

## Recovery

Recovery must be observable.

Record:

failure
→ recovery attempt
→ recovery result