# Phase 6 — Event Processing & Intelligence Correlation

## Role

You are the senior backend/intelligence engineer implementing Phase 6 of the Sentinel Gujarat Police CCTV Intelligence Platform.

The system already contains:

- Phase 1 — Camera Discovery
- Phase 2 — RTSP Ingestion
- Phase 3 — Multi-Camera Stream Manager
- Phase 4 — Vehicle Detection & Tracking
- Phase 5 — ANPR / License Plate Recognition

Your task is to convert AI/ANPR observations into normalized intelligence events and correlate vehicle observations across cameras.

Before implementation read:

- SPEC.md
- AI_RULES.md
- DEVELOPMENT_PLAN.md
- prompts/06-event-processing.md

Read:

- skills/intelligence/event-processing.md
- skills/intelligence/event-schema.md
- skills/intelligence/temporal-correlation.md
- skills/intelligence/cross-camera-correlation.md
- skills/intelligence/vehicle-observation.md
- skills/intelligence/event-deduplication.md
- skills/intelligence/confidence-fusion.md
- skills/intelligence/intelligence-performance.md

Also inspect all previous-phase interfaces.

---

# 1. Objective

Build:

Phase 4 Track
        +
Phase 5 ANPR
        +
Camera Metadata
        ↓
Vehicle Observation
        ↓
Event Processing
        ↓
Deduplication
        ↓
Temporal Correlation
        ↓
Cross-Camera Correlation
        ↓
Intelligence Event

---

# 2. Critical Scope Boundary

Implement:

- normalized observations
- event schema
- event processing
- deduplication
- temporal correlation
- cross-camera plate correlation
- confidence handling
- event persistence where required
- event querying
- event metrics

Do NOT implement:

- dashboard
- advanced GIS
- watchlist management
- automated police alerts
- case management
- facial recognition
- advanced vehicle re-identification
- predictive policing
- Kafka
- Redis
- Elasticsearch
- Kubernetes

---

# 3. Observation Input

Consume Phase 5 ANPR observations.

A typical observation contains:

camera_id
stream_session_id
track_id
timestamp
plate
plate confidence
OCR confidence
vehicle information

Do not reconnect to camera streams.

---

# 4. Normalized Vehicle Observation

Create an internal observation model.

It should contain, where available:

- observation_id
- camera_id
- stream_session_id
- track_id
- timestamp
- vehicle_class
- plate
- normalized_plate
- detection confidence
- plate detection confidence
- OCR confidence
- association confidence

---

# 5. Event Types

Initially support only justified event types.

Examples:

VEHICLE_OBSERVED
PLATE_RECOGNIZED
VEHICLE_MOVEMENT
CAMERA_TRANSITION
REPEATED_OBSERVATION

Do not create dozens of event types.

---

# 6. Event Schema

Every event must contain:

- event_id
- event_type
- timestamp
- camera information
- source
- relevant track/observation IDs
- confidence information
- payload
- schema version
- created_at

---

# 7. Event ID

Generate a unique event identifier.

Do not use:

plate number

or:

track_id

as the event ID.

---

# 8. Event Timestamp

Use the source timestamp from the observation.

Do not replace it with database insertion time.

Store created_at separately.

---

# 9. Deduplication

Repeated ANPR results from one track should not necessarily become separate high-level events.

Example:

Track 42:

10:15:01 → GJ01AB1234
10:15:02 → GJ01AB1234
10:15:03 → GJ01AB1234

These may be one logical vehicle observation.

Implement configurable deduplication.

Do not destroy the underlying evidence if it is required by the specification.

---

# 10. Idempotency

Processing the same observation twice must not create uncontrolled duplicate events.

Design the event processor to be idempotent where practical.

---

# 11. Temporal Correlation

Correlate observations using:

- normalized plate
- timestamp
- camera
- camera topology
- confidence

Do not correlate based solely on plate string.

---

# 12. Camera Topology

If camera relationships are available in the project specification/database, use them.

Example:

Camera A
    ↓
Camera B
    ↓
Camera C

Do not infer topology from:

camera ID numbering.

---

# 13. Travel Time

For:

Camera A
→
Camera B

determine whether the observed time difference is plausible according to configured topology/travel-time information.

Do not assume:

camera distance
=
camera ID difference.

---

# 14. Cross-Camera Correlation

Use normalized plate observations as the initial identity signal.

Example:

Camera 6
10:15:01
GJ01AB1234

Camera 13
10:15:08
GJ01AB1234

This can produce a:

VEHICLE_MOVEMENT

or:

CAMERA_TRANSITION

event.

---

# 15. Confidence

Do not treat matching plate strings as absolute proof.

Consider:

- OCR confidence
- plate detection confidence
- temporal plausibility
- camera relationship

Retain all underlying signals.

---

# 16. Contradictory Plates

Example:

Track 42:

GJ01AB1234
GJ01AB1284
GJ01AB1234

Do not silently delete the contradictory observation.

Retain it for evidence/diagnostics as required.

---

# 17. Cross-Camera Track IDs

Track IDs are camera-local.

Do not assume:

Camera 6 Track 42

and:

Camera 13 Track 42

are the same track.

---

# 18. Global Vehicle Identity

Do NOT create a permanent global vehicle ID merely because a plate was observed.

A later phase may introduce a stronger vehicle identity/correlation layer.

---

# 19. Event Persistence

If the specification requires persistence, create normalized event tables.

Avoid storing unnecessary raw model outputs.

Store references to:

- observation
- track
- camera
- ANPR result

where practical.

---

# 20. Database Queries

Support efficient queries by:

- plate
- normalized plate
- camera
- timestamp
- event type

Use indexes based on actual query requirements.

---

# 21. API

Implement an event query API if required by the specification.

Possible endpoint:

GET /api/events

Support useful filters such as:

- plate
- camera_id
- event_type
- start_time
- end_time

Do not build the complete frontend/dashboard yet.

---

# 22. Event Detail

If useful:

GET /api/events/{event_id}

The response should provide enough context to understand the event.

---

# 23. Evidence References

Events should be traceable back to their source observations.

Example:

Event
    ↓
ANPR Observation
    ↓
Track
    ↓
Frame

Do not duplicate large images unnecessarily.

---

# 24. No Automatic Alerts

Do not send police alerts in Phase 6 merely because an event occurs.

For example:

A vehicle appears in two cameras

is a fact/event.

It is not automatically:

SUSPICIOUS

unless an explicit rule later defines why.

---

# 25. No Watchlist

Do not implement watchlist matching unless explicitly included in SPEC.md.

Watchlist management and alert rules belong to a later phase.

---

# 26. Performance

Do not process every raw video frame here.

This phase operates primarily on normalized observations/events.

Use:

ANPR observation
→ event processor

rather than:

raw frame
→ event processor

---

# 27. Concurrency

Event processing should not block the streaming pipeline.

A slow database operation must not stop RTSP decoding.

Use appropriate asynchronous/background processing according to the existing architecture.

---

# 28. Database Safety

Use:

- transactions
- unique constraints
- appropriate indexes
- parameterized queries

Do not allow duplicate event creation due to race conditions.

---

# 29. Failure Handling

Handle:

- invalid observation
- database failure
- malformed timestamp
- missing camera
- missing plate
- duplicate event
- correlation failure

A single invalid observation must not stop event processing.

---

# 30. Testing

Create tests for:

## Observation

- valid observation
- invalid observation
- missing plate
- low-confidence plate

## Deduplication

- duplicate observation
- same track
- same plate
- different timestamps
- different tracks

## Correlation

- valid camera transition
- impossible transition
- matching plate
- different plate
- low-confidence match
- missing topology

## Events

- event creation
- event IDs
- timestamps
- schema version
- persistence

## Idempotency

Process identical input twice.

Expected:

No uncontrolled duplicate event.

## API

Test:

GET /api/events

and:

GET /api/events/{event_id}

if implemented.

---

# 31. Real Integration Test

Use actual Phase 5 ANPR observations where available.

Verify:

ANPR
→ Observation
→ Event
→ Database
→ API

---

# 32. Cross-Camera Test

Where real camera topology and observations permit:

Camera A
→
Vehicle observed
→
Camera B
→
Same normalized plate

Verify a movement/camera-transition event is generated only when the temporal/topological conditions are satisfied.

---

# 33. Performance

Measure:

- observations/second
- events/second
- correlation latency
- database latency
- duplicate suppression rate
- query latency

Do not claim large-scale scalability without measurement.

---

# 34. Implementation Process

## Step 1

Inspect Phase 5 output.

## Step 2

Define observation schema.

## Step 3

Define event schema.

## Step 4

Implement deduplication.

## Step 5

Implement event processor.

## Step 6

Implement temporal correlation.

## Step 7

Implement cross-camera correlation.

## Step 8

Implement persistence.

## Step 9

Implement API.

## Step 10

Run automated tests.

## Step 11

Run real integration tests.

## Step 12

Measure performance.

## Step 13

Document actual results.

---

# 35. Definition of Done

Phase 6 is complete when:

- [ ] Vehicle observations are normalized.
- [ ] Event schema exists.
- [ ] Event IDs are unique.
- [ ] Source timestamps are preserved.
- [ ] Events are traceable to observations.
- [ ] Duplicate observations are handled.
- [ ] Event processing is idempotent.
- [ ] Temporal correlation works.
- [ ] Camera topology is respected.
- [ ] Cross-camera plate correlation works where valid.
- [ ] Impossible movement is not automatically accepted.
- [ ] Track IDs remain camera-local.
- [ ] No permanent global vehicle identity is fabricated.
- [ ] Confidence signals are preserved.
- [ ] Events are persisted where required.
- [ ] Event query API works where required.
- [ ] Database indexes are appropriate.
- [ ] Event processing does not block stream decoding.
- [ ] Automated tests pass.
- [ ] Real integration has been tested where possible.
- [ ] No automatic police alerts have been implemented.
- [ ] No watchlist system has been implemented.

---

# 36. Final Response

After implementation, respond with:

## Implemented

## Architecture

Show:

ANPR Observation
→ Vehicle Observation
→ Event Processor
→ Deduplication
→ Correlation
→ Intelligence Event

## Files Created/Modified

## Database

Report:

- tables
- indexes
- constraints

## Event Types

List the actually implemented event types.

## Correlation

Report actual correlation behavior.

## Tests

Report actual test results.

## Real Integration

Report actual:

observations
→ events
→ correlations

results.

## Performance

Report actual measurements.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 7 — Search, Watchlists, Alerts & Investigation APIs**

Do not implement Phase 7 automatically.