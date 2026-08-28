# Failure Recovery Skill

## Purpose

Validate recovery from realistic failures.

---

# Test

## Camera Failure

Disconnect one camera.

Expected:

affected camera:
RECONNECTING/FAILED

other cameras:
RUNNING

---

## AI Failure

Cause inference failure.

Expected:

streaming remains operational.

---

## OCR Failure

Cause OCR failure.

Expected:

vehicle detection continues.

---

## Database Failure

Temporarily interrupt database access.

Expected:

controlled errors/recovery.

---

## Backend Restart

Restart backend.

Expected:

frontend reconnects/reloads state.

---

## GPU Failure

Where testable:

Expected behavior follows configured fallback.

---

## Recovery

For every failure record:

failure
→ detection
→ recovery
→ restored state

---

# No Silent Failure

The dashboard must not display stale "healthy" information indefinitely.