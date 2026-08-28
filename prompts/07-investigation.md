# Phase 7 — Search, Watchlists, Alerts & Investigation APIs

## Role

You are the senior backend/security engineer implementing Phase 7 of the Sentinel Gujarat Police CCTV Intelligence Platform.

The system already contains:

- Phase 1 — Camera Discovery
- Phase 2 — RTSP Ingestion
- Phase 3 — Multi-Camera Stream Manager
- Phase 4 — Vehicle Detection & Tracking
- Phase 5 — ANPR
- Phase 6 — Event Processing & Intelligence Correlation

Your task is to make the generated intelligence operationally searchable and investigateable.

Before implementation read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/07-investigation.md

Read:

- skills/investigation/search.md
- skills/investigation/search-indexing.md
- skills/investigation/watchlists.md
- skills/investigation/alert-rules.md
- skills/investigation/alert-delivery.md
- skills/investigation/investigation-timeline.md
- skills/investigation/evidence.md
- skills/investigation/access-control.md
- skills/investigation/investigation-performance.md

Also read relevant:

- architecture skills
- database skills
- backend skills
- testing skills
- Phase 6 event-processing skills

Inspect the existing implementation before changing anything.

---

# 1. Objective

Implement operational investigation functionality:

Event Database
    ↓
Search
    ↓
Timeline
    ↓
Watchlists
    ↓
Matching
    ↓
Alerts
    ↓
Investigation APIs

---

# 2. Critical Scope Boundary

Implement:

- event search
- plate search
- camera/time filtering
- vehicle timeline
- watchlists
- watchlist entries
- watchlist matching
- alert generation
- alert lifecycle
- evidence references
- authorization
- audit logging
- investigation APIs

Do NOT implement:

- predictive policing
- facial recognition
- automated criminal classification
- behavioral profiling
- advanced re-identification
- public-facing portals
- mobile app
- advanced GIS
- Kafka
- Redis
- Elasticsearch
- Kubernetes

---

# 3. Search API

Implement a searchable event API.

Potential:

GET /api/events

Support:

- normalized plate
- camera_id
- event_type
- start_time
- end_time
- vehicle_class
- minimum confidence

Use the project's existing API conventions.

---

# 4. Pagination

All historical queries must be paginated.

Do not return unlimited event history.

Return enough metadata for clients to navigate pages.

---

# 5. Exact Plate Search

Support exact normalized plate search.

Example:

GJ01AB1234

must return observations/events associated with that normalized plate.

---

# 6. Partial Plate Search

If implemented, clearly distinguish partial search from exact search.

Example:

GJ01

must not be treated as an exact match for:

GJ01AB1234.

---

# 7. Time Range

Support:

start_time
end_time

Use source observation/event timestamps.

Validate:

start_time <= end_time

---

# 8. Camera Search

Allow filtering by:

camera_id

Do not identify cameras by name internally.

---

# 9. Event Search

Allow filtering by:

event_type

Use only event types actually implemented in Phase 6.

---

# 10. Vehicle Timeline

Implement a timeline query such as:

GET /api/investigations/vehicles/{plate}/timeline

The exact route may follow project conventions.

Return chronological observations.

Each timeline item should contain:

- timestamp
- camera
- location
- event type
- plate
- confidence
- track ID where available
- evidence reference where available

---

# 11. Timeline Ordering

Use source timestamps.

Do not sort primarily by database insertion time.

---

# 12. Missing Data

Do not fabricate:

- camera location
- timestamp
- plate
- track ID

Represent missing information explicitly.

---

# 13. Watchlist

Implement watchlist CRUD only as required.

Possible:

POST /api/watchlists
GET /api/watchlists
GET /api/watchlists/{id}
PUT /api/watchlists/{id}
DELETE /api/watchlists/{id}

Follow existing API conventions.

---

# 14. Watchlist Entries

Support:

POST /api/watchlists/{id}/entries
GET /api/watchlists/{id}/entries
DELETE /api/watchlists/{id}/entries/{entry_id}

where required.

---

# 15. Watchlist Matching

When a Phase 6 event contains a normalized plate:

lookup active watchlist entries.

If:

normalized_plate == active_watchlist_entry.normalized_plate

generate a watchlist-match result.

---

# 16. Confidence Threshold

Do not alert on unreliable OCR automatically.

Use configurable minimum confidence requirements.

Consider relevant confidence signals from Phase 5.

Do not hide the underlying confidence values.

---

# 17. Duplicate Matches

Repeated ANPR observations of the same track must not create unlimited duplicate alerts.

Use Phase 6 deduplication concepts.

---

# 18. Alert

Create a persistent alert containing:

- alert_id
- rule_id
- event_id
- timestamp
- severity
- status
- message
- plate
- camera
- confidence

Do not fabricate severity.

---

# 19. Alert Lifecycle

Support:

NEW
ACKNOWLEDGED
RESOLVED
DISMISSED

Only implement states required by the specification.

---

# 20. Alert APIs

Potential:

GET /api/alerts
GET /api/alerts/{alert_id}

and lifecycle operations.

Authorization must be enforced.

---

# 21. Alert Audit

Record:

- who acknowledged
- who resolved
- who dismissed
- timestamp
- previous state
- new state

---

# 22. Evidence

Ensure investigators can trace:

Alert
 ↓
Event
 ↓
ANPR Observation
 ↓
Track
 ↓
Frame

Do not duplicate large image data unnecessarily.

---

# 23. Evidence Access

Protect evidence endpoints using authorization.

Do not expose evidence to unauthenticated clients.

---

# 24. Authentication

Protected investigation APIs must require authentication.

Do not leave watchlist/alert administration publicly accessible.

---

# 25. Authorization

Implement role/permission checks appropriate to the existing authentication architecture.

Possible roles:

ADMIN
OPERATOR
INVESTIGATOR
VIEWER

Use only roles justified by the project requirements.

---

# 26. Audit Logging

Audit sensitive operations such as:

- watchlist creation
- watchlist modification
- watchlist deletion
- alert acknowledgement
- alert resolution
- evidence access
- administrative operations

Follow security/privacy requirements from AI_RULES.md.

---

# 27. Database

Add migrations for:

- watchlists
- watchlist entries
- alerts
- audit records

Only create additional tables where required.

Use foreign keys and constraints appropriately.

---

# 28. Database Indexes

Optimize:

- normalized_plate
- timestamp
- camera_id
- event_type
- alert status
- watchlist entry plate

Consider:

(normalized_plate, timestamp)

for vehicle timeline queries.

---

# 29. Search Performance

Verify important queries with actual database query plans where practical.

Do not introduce Elasticsearch/OpenSearch merely because search functionality exists.

---

# 30. API Security

Prevent:

- SQL injection
- unauthorized access
- IDOR
- unrestricted historical queries
- excessive result sizes

Use parameterized database queries.

---

# 31. Rate Limiting

If an existing API gateway/security layer exists, use it.

Do not introduce a complex rate-limiting system unnecessarily.

---

# 32. Error Handling

Return appropriate errors for:

- invalid plate
- invalid time range
- missing event
- missing watchlist
- missing alert
- unauthorized operation
- forbidden operation
- database failure

Do not expose internal stack traces.

---

# 33. Testing

Create tests for:

## Search

- exact plate
- partial plate if supported
- camera filter
- event type
- time range
- pagination
- empty result

## Timeline

- chronological ordering
- multiple cameras
- missing data
- confidence preservation

## Watchlists

- create
- update
- delete
- add entry
- remove entry
- duplicate entry
- inactive entry

## Matching

- matching plate
- non-matching plate
- low confidence
- duplicate observation
- multiple watchlists

## Alerts

- creation
- deduplication
- acknowledgement
- resolution
- dismissal
- authorization

## Security

- unauthenticated request
- unauthorized role
- forbidden operation
- IDOR attempt

---

# 34. Integration Testing

Test:

Phase 5 ANPR
    ↓
Phase 6 Event
    ↓
Watchlist
    ↓
Match
    ↓
Alert
    ↓
Investigation API

Verify the complete chain.

---

# 35. Investigation Scenario

Create a test scenario:

Vehicle:

GJ01AB1234

Observed:

Camera 6
→ Camera 13
→ Camera 26

Then:

1. search plate
2. retrieve timeline
3. create watchlist
4. add plate
5. process a new matching event
6. verify alert
7. acknowledge alert
8. verify audit record

Use test data.

Do not fabricate real operational results.

---

# 36. Privacy and Security

Treat plate and vehicle movement information as sensitive operational data.

Apply:

- authentication
- authorization
- auditability
- minimal exposure
- appropriate retention

Do not expose data through public endpoints.

---

# 37. No Predictive Policing

Do not implement algorithms that classify people/vehicles as inherently suspicious based on movement patterns.

This phase should expose factual observations and explicitly configured rules.

---

# 38. No Automatic Criminal Classification

A watchlist match is an operational rule result.

It must not automatically label a person or vehicle as criminal.

---

# 39. Performance Testing

Measure:

- exact plate search latency
- timeline query latency
- event search latency
- watchlist lookup latency
- alert creation latency

Test realistic historical ranges.

---

# 40. Implementation Process

## Step 1

Inspect Phase 6 events and database schema.

## Step 2

Design:

- search API
- timeline API
- watchlist model
- matching engine
- alert model
- authorization
- audit model

## Step 3

Implement database migrations.

## Step 4

Implement search.

## Step 5

Implement timeline.

## Step 6

Implement watchlists.

## Step 7

Implement matching.

## Step 8

Implement alerts.

## Step 9

Implement authorization/auditing.

## Step 10

Run automated tests.

## Step 11

Run integration scenario.

## Step 12

Measure performance.

## Step 13

Document actual behavior.

---

# 41. Definition of Done

Phase 7 is complete when:

- [ ] Event search works.
- [ ] Plate search works.
- [ ] Camera filtering works.
- [ ] Time filtering works.
- [ ] Pagination works.
- [ ] Vehicle timeline works.
- [ ] Timeline preserves source timestamps.
- [ ] Watchlists work.
- [ ] Watchlist entries work.
- [ ] Active/inactive status works.
- [ ] Watchlist matching works.
- [ ] Duplicate alerts are controlled.
- [ ] Alerts are persisted.
- [ ] Alert lifecycle works.
- [ ] Evidence references are available.
- [ ] Authentication is enforced.
- [ ] Authorization is enforced.
- [ ] Sensitive operations are audited.
- [ ] Database indexes are appropriate.
- [ ] Historical queries are bounded/paginated.
- [ ] Security tests pass.
- [ ] Integration scenario passes.
- [ ] Performance is measured.
- [ ] No predictive-policing functionality is implemented.

---

# 42. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show:

Event
→ Search
→ Timeline
→ Watchlist
→ Matching
→ Alert
→ Investigation

## Files Created/Modified

## Database

Report:

- migrations
- tables
- indexes
- constraints

## APIs

List actually implemented endpoints.

## Watchlist Test

Report actual result.

## Alert Test

Report actual result.

## Investigation Scenario

Report:

search
→ timeline
→ watchlist
→ match
→ alert
→ acknowledgement

## Security

Report:

- authentication
- authorization
- audit logging
- security tests

## Performance

Report actual query/API measurements.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 8 — Operations Dashboard & Visualization**

Do not implement Phase 8 automatically.