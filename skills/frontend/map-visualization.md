# Map Visualization Skill

## Purpose

Display cameras and vehicle movement geographically.

---

## Camera Map

Show:

- camera location
- camera status
- camera ID
- selected camera details

---

## Movement

Where Phase 6 provides a valid movement event:

Camera A
→
Camera B

the UI may visualize the transition.

---

## Important

Do not draw movement paths based merely on camera ID order.

Use backend-provided correlation.

---

## Coordinates

Use coordinates from the camera registry.

Do not invent locations.

---

## Uncertainty

If a correlation is uncertain, communicate that.

Do not display uncertain movement as confirmed fact.

---

## Map Technology

Use a map library compatible with the project's frontend stack.

Do not introduce multiple mapping libraries.

---

## Privacy

Do not expose sensitive camera information to unauthorized users.