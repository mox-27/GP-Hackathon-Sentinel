# Vehicle Observation Skill

## Purpose

Represent a vehicle sighting as a structured observation.

---

## Observation

A vehicle observation can combine:

- camera
- timestamp
- track
- vehicle class
- bounding box
- plate
- confidence

---

## Example

VehicleObservation:

camera_id:
6

track_id:
42

timestamp:
2026-08-27T10:15:01

vehicle_class:
car

plate:
GJ01AB1234

---

## Identity

The observation is not necessarily a permanent vehicle identity.

---

## Multiple Observations

One vehicle may produce:

Observation A
Observation B
Observation C

The system should preserve these rather than creating unnecessary duplicates.

---

## Source

Track and ANPR information should remain traceable.

---

## Data Quality

An observation should identify whether:

- plate is confirmed
- plate is partial
- plate is low confidence
- plate is unavailable

---

## No Fabrication

Missing plate information must remain missing.

Do not infer a plate from previous observations without a defined correlation rule.