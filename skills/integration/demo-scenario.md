# Demo Scenario Skill

## Purpose

Create a deterministic hackathon demonstration.

---

# Scenario

Use a controlled test vehicle/plate scenario.

Example:

GJ01AB1234

Observed at:

Camera 6
Camera 13
Camera 26

---

# Flow

1. Camera stream begins.
2. Vehicle is detected.
3. Vehicle receives track ID.
4. License plate is detected.
5. OCR recognizes plate.
6. ANPR observation is created.
7. Event is generated.
8. Vehicle is observed at another camera.
9. Cross-camera correlation occurs.
10. Investigator searches plate.
11. Timeline is displayed.
12. Plate is added to a test watchlist.
13. Vehicle is observed again.
14. Watchlist match occurs.
15. Alert is generated.
16. Operator acknowledges alert.
17. Audit record is created.

---

# Demo Requirements

The demonstration must be:

- deterministic
- reproducible
- short
- understandable

---

# Avoid

Do not depend entirely on:

- live internet
- unpredictable camera availability
- external APIs
- manually triggered AI behavior

---

# Fallback

Provide recorded/test streams if live Sentinel streams are unavailable.

Clearly label them as demo/test data.

Do not present synthetic data as real police observations.