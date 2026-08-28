# Test Data Skill

## Purpose

Provide safe, deterministic data for development and demonstration.

---

## Test Data

Use clearly synthetic/test identifiers.

Examples:

TEST001
TEST002

or explicitly documented demo plates.

---

## Camera Data

Use:

- test camera IDs
- test locations
- recorded streams

where real cameras are unavailable.

---

## Event Data

Create deterministic sequences.

Example:

T1:
Camera 6

T2:
Camera 13

T3:
Camera 26

---

## Ground Truth

Where possible, maintain expected results.

Example:

Input:
Vehicle A

Expected:
3 observations

Expected:
1 movement sequence

---

## No Real Operational Data

Do not package sensitive operational information into the repository.

---

## Reproducibility

Test fixtures should be version-controlled.

---

## Reset

Provide a way to reset demo data to a known state.