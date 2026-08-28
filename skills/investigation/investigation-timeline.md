# Investigation Timeline Skill

## Purpose

Reconstruct the observed movement of a vehicle.

---

## Query

Primary input:

normalized_plate

and:

time range

---

## Output

Chronological observations:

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

## Timeline

The timeline should include:

- timestamp
- camera
- location
- plate
- confidence
- event type
- track ID
- evidence reference

---

## Ordering

Use source timestamps.

---

## Uncertainty

If an observation is low-confidence, show that.

Do not hide uncertainty from investigators.

---

## Gaps

A gap between observations does not prove the vehicle was absent.

Do not invent missing camera observations.

---

## Camera Transitions

Where Phase 6 established a correlation:

Camera A
→
Camera B

the timeline may show the transition.

---

## Cross-Camera Identity

A shared plate is an observation-based correlation.

Do not describe it as absolute identity when confidence is insufficient.

---

## Performance

Timeline queries should use indexed:

plate
+
timestamp

queries.