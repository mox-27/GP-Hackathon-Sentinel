# Phase 8 — Operations Dashboard & Visualization

## Role

You are the senior frontend engineer implementing Phase 8 of the Sentinel Gujarat Police CCTV Intelligence Platform.

The backend already provides:

- camera registry
- stream management
- AI detection
- vehicle tracking
- ANPR
- event processing
- cross-camera correlation
- search
- watchlists
- alerts
- investigation APIs

Your task is to build the operational web dashboard.

Before implementation read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/08-dashboard.md

Read:

- skills/frontend/dashboard.md
- skills/frontend/dashboard-layout.md
- skills/frontend/camera-grid.md
- skills/frontend/map-visualization.md
- skills/frontend/investigation-ui.md
- skills/frontend/alert-ui.md
- skills/frontend/realtime-updates.md
- skills/frontend/frontend-security.md
- skills/frontend/frontend-performance.md

Also inspect the backend API contracts.

Do not invent API endpoints that do not exist.

---

# 1. Objective

Build a web-based Sentinel command center.

Primary screens:

1. Dashboard
2. Cameras
3. Alerts
4. Investigations
5. Watchlists
6. System Health

Use only functionality supported by the backend.

---

# 2. Frontend Stack

Use the project's selected frontend framework.

Do not introduce another frontend framework.

Use the project's existing design system where available.

---

# 3. Dashboard

Display:

- total cameras
- online cameras
- offline cameras
- reconnecting cameras
- active alerts
- recent ANPR observations
- AI health

---

# 4. Camera View

Provide:

- camera list
- search/filter
- camera status
- location
- FPS
- AI status
- selected camera detail

If live video is supported by the backend, display it.

Do not expose RTSP credentials.

---

# 5. Camera Grid

Do not automatically open every camera stream.

Use a scalable camera-view strategy.

For example:

camera thumbnails
→
select camera
→
open live view

---

# 6. AI Overlay

If backend provides detection/track metadata:

show:

- vehicle bounding boxes
- track IDs where appropriate
- plate region where supported

Do not run AI inference in the browser.

---

# 7. Alerts

Create an alert page.

Display:

- severity
- plate
- camera
- timestamp
- status
- rule

Allow authorized users to:

- acknowledge
- resolve
- dismiss

where supported.

---

# 8. Investigation

Create a plate investigation workflow.

Example:

Search:

GJ01AB1234

Then display:

- observations
- timeline
- cameras
- timestamps
- confidence
- movement events
- evidence

---

# 9. Timeline

Display chronological vehicle observations.

Example:

Camera 6
10:15:01

↓

Camera 13
10:15:08

↓

Camera 26
10:16:42

Only display transitions supported by backend correlation.

---

# 10. Map

Provide a map view if camera coordinates are available.

Display:

- camera markers
- status
- selected camera
- validated movement transitions

Do not infer routes in the frontend.

---

# 11. Watchlists

Provide an authorized watchlist management interface.

Support:

- list watchlists
- create
- update
- activate/deactivate
- add entries
- remove entries

Use backend APIs.

---

# 12. Search

Provide filters:

- plate
- camera
- event type
- start time
- end time
- confidence

Use paginated backend APIs.

---

# 13. Evidence

Display evidence references available through backend APIs.

Do not expose unauthorized evidence.

---

# 14. Authentication

Implement the existing authentication system.

Protected screens must require authentication.

---

# 15. Authorization

Frontend should adapt to user permissions.

Examples:

VIEWER:

can view permitted information.

INVESTIGATOR:

can investigate.

ADMIN:

can manage watchlists/system settings.

Use actual backend roles.

---

# 16. Backend Is Authoritative

Never rely on frontend role checks for security.

Backend must enforce:

- authentication
- authorization
- evidence access
- watchlist modification
- alert modification

---

# 17. Realtime

Use the simplest appropriate mechanism.

Start with REST polling if sufficient.

Use WebSocket/SSE where required.

The UI must recover after connection loss.

---

# 18. State

Clearly display:

- loading
- empty
- error
- offline
- reconnecting

Do not show blank screens without explanation.

---

# 19. API Errors

Handle:

401
403
404
409
422
500

appropriately.

Do not expose backend stack traces.

---

# 20. Responsive UI

Support:

- desktop
- laptop
- tablet

Desktop is the primary target.

---

# 21. Accessibility

Ensure:

- keyboard navigation
- visible focus
- readable text
- adequate contrast
- semantic labels

Do not rely only on color for status.

---

# 22. Performance

Do not:

- load every camera simultaneously
- fetch unlimited event history
- download full-resolution evidence unnecessarily
- create one realtime connection per camera

Use:

- pagination
- lazy loading
- caching
- virtualization where appropriate

---

# 23. Security

Never expose:

- RTSP credentials
- API secrets
- database credentials

Do not store sensitive investigation information unnecessarily in browser storage.

---

# 24. Testing

Create frontend tests for:

## Dashboard

- loading
- metrics
- camera status
- alerts

## Cameras

- list
- filtering
- status
- selected camera

## Alerts

- list
- detail
- acknowledge
- resolve
- authorization

## Investigation

- search
- results
- timeline
- empty state
- error state

## Watchlists

- list
- create
- update
- entries
- authorization

## Security

- unauthenticated access
- unauthorized action

---

# 25. Integration Testing

Test:

Login
 ↓
Dashboard
 ↓
Camera
 ↓
ANPR Event
 ↓
Search Plate
 ↓
Timeline
 ↓
Watchlist
 ↓
Alert
 ↓
Alert Acknowledgement

---

# 26. Demo Scenario

Create a reproducible demo scenario using test data.

Example:

Vehicle:

GJ01AB1234

Observed:

Camera 6
→ Camera 13
→ Camera 26

Then:

1. Search plate.
2. Display timeline.
3. Display camera locations.
4. Add plate to test watchlist.
5. Generate/process matching event.
6. Display alert.
7. Acknowledge alert.
8. Show audit information.

Do not use real operational/personal data for demo fixtures.

---

# 27. Implementation Process

## Step 1

Inspect backend API contracts.

## Step 2

Create frontend architecture.

## Step 3

Implement authentication.

## Step 4

Implement application shell/navigation.

## Step 5

Implement dashboard.

## Step 6

Implement camera view.

## Step 7

Implement alerts.

## Step 8

Implement investigation search.

## Step 9

Implement vehicle timeline.

## Step 10

Implement watchlists.

## Step 11

Implement map.

## Step 12

Implement realtime updates where justified.

## Step 13

Add loading/error/empty states.

## Step 14

Run tests.

## Step 15

Run complete integration scenario.

## Step 16

Optimize performance.

## Step 17

Document deployment.

---

# 28. Definition of Done

Phase 8 is complete when:

- [ ] Dashboard works.
- [ ] Authentication works.
- [ ] Authorization works.
- [ ] Camera list works.
- [ ] Camera status works.
- [ ] Live camera view works if backend supports it.
- [ ] AI overlays work if supported.
- [ ] Alert list works.
- [ ] Alert detail works.
- [ ] Alert lifecycle works.
- [ ] Investigation search works.
- [ ] Vehicle timeline works.
- [ ] Camera map works where coordinates exist.
- [ ] Watchlist management works.
- [ ] Evidence access respects authorization.
- [ ] Loading states work.
- [ ] Empty states work.
- [ ] Error states work.
- [ ] Realtime updates work where implemented.
- [ ] Frontend performance is measured.
- [ ] Security tests pass.
- [ ] Integration scenario passes.
- [ ] No AI logic is duplicated in the frontend.

---

# 29. Final Response

After implementation, respond with:

## Implemented

## Frontend Architecture

## Pages

List actual pages.

## APIs Used

List actual backend endpoints.

## Authentication

Describe actual implementation.

## Authorization

Describe actual roles/permissions.

## Dashboard

Describe implemented widgets.

## Camera View

Describe actual functionality.

## Investigation

Describe:

search
→ timeline
→ map
→ evidence

## Alerts

Describe:

watchlist
→ match
→ alert
→ acknowledgement

## Testing

Report actual results.

## Performance

Report actual measurements.

## Issues

List unresolved issues.

## Next Phase

State:

**Phase 9 — Production Deployment, GPU Optimization & Scale Testing**

Do not implement Phase 9 automatically.