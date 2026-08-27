# Phase 1 — Sentinel Camera Discovery & Registry

## Role

You are the lead backend engineer implementing Phase 1 of the Sentinel Gujarat Police CCTV Intelligence Platform.

You are working on an existing repository.

Before making any changes, read:

- `SPEC.md`
- `AI_RULES.md`
- `DEVELOPMENT_PLAN.md`
- `prompts/01-camera-discovery.md`
- `skills/architecture/system-architecture.md`
- `skills/architecture/service-boundaries.md`
- `skills/backend/fastapi.md`
- `skills/backend/error-handling.md`
- `skills/database/postgresql.md`
- `skills/database/migrations.md`
- `skills/devops/environment-config.md`
- `skills/testing/testing-strategy.md`
- `skills/sentinel/sentinel-integration.md`
- `skills/sentinel/camera-api.md`
- `skills/sentinel/camera-registry.md`
- `skills/sentinel/camera-metadata-validation.md`

Inspect the existing implementation before creating or modifying files.

Do not blindly overwrite existing code.

---

# 1. Objective

Implement the first real Sentinel integration.

The system must:

1. Connect to the Sentinel camera discovery API.
2. Retrieve camera metadata.
3. Validate the response.
4. Normalize Sentinel camera records.
5. Store cameras in PostgreSQL.
6. Update existing cameras without creating duplicates.
7. Expose the normalized camera registry through the backend API.
8. Handle Sentinel API failures safely.
9. Provide tests for the integration.

The target flow is:

Sentinel
    ↓
GET /api/ingest
    ↓
Sentinel API Client
    ↓
Response Validation
    ↓
Camera Normalization
    ↓
Camera Registry
    ↓
PostgreSQL
    ↓
FastAPI
    ↓
GET /api/cameras

---

# 2. Critical Scope Boundary

This phase is ONLY about camera discovery and registration.

DO NOT implement:

- RTSP connection
- FFmpeg
- GStreamer
- WebRTC playback
- HLS playback
- video decoding
- OpenCV stream processing
- YOLO
- object detection
- object tracking
- ANPR
- OCR
- vehicle search
- watchlists
- alerts
- GIS coordinates
- cross-camera correlation
- Kafka
- Redis
- RabbitMQ
- Kubernetes

Those belong to later phases.

---

# 3. Sentinel API

The camera discovery endpoint is:

GET /api/ingest

The endpoint returns a JSON object containing a camera collection.

Expected conceptual structure:

{
    "cameras": [
        {
            "id": "...",
            "number": 1,
            "name": "...",
            "location": "...",
            "codec": "...",
            "live": true,
            "width": 1920,
            "height": 1080,
            "fps": 25.0,
            "bitrate_kbps": 1000,
            "bits_per_pixel": 0.03,
            "rtsp_url": "...",
            "webrtc_url": "...",
            "hls_live_url": "..."
        }
    ]
}

Use the actual Sentinel response format supplied during project development.

Do not invent additional Sentinel fields.

---

# 4. Configuration

The Sentinel API base URL must be configurable.

Use:

SENTINEL_API_BASE_URL

Do not hard-code the Sentinel API URL inside the service implementation.

The final endpoint should be constructed safely from configuration.

Do not hard-code:

- credentials
- tokens
- API keys

---

# 5. Sentinel Client

Create a dedicated Sentinel API client/service.

Conceptually:

SentinelClient
    └── get_cameras()

Responsibilities:

- make HTTP request
- enforce timeout
- validate HTTP response
- parse JSON
- return structured external data
- raise appropriate integration errors

Do not put Sentinel HTTP requests directly inside FastAPI route handlers.

---

# 6. HTTP Timeout

The Sentinel API request must have a finite timeout.

Do not allow the backend to wait indefinitely for Sentinel.

Use a reasonable configurable/default timeout.

If the timeout occurs:

- log the failure
- return an appropriate application-level error
- do not corrupt existing camera data

---

# 7. External API Failure Handling

Handle at least:

- connection failure
- timeout
- HTTP 4xx
- HTTP 5xx
- malformed JSON
- missing `cameras`
- invalid camera record

Do not expose raw exception details to API consumers.

Example client-facing response:

{
    "detail": "Sentinel camera discovery failed"
}

Detailed diagnostics should remain in application logs.

---

# 8. Camera Identity

The Sentinel `id` field is the primary camera identity.

Use it as the application's stable camera identifier.

Do NOT use:

- camera name
- location
- number
- RTSP URL

as the primary key.

The database must prevent duplicate camera IDs.

---

# 9. Camera Normalization

Create an internal normalized camera representation.

Do not use raw Sentinel JSON throughout the application.

Use:

Sentinel Response
    ↓
External DTO
    ↓
Internal Camera Model
    ↓
Database

This protects the application from future changes to Sentinel's API representation.

---

# 10. Camera Metadata

Support the following Sentinel metadata:

- id
- number
- name
- location
- codec
- live
- width
- height
- fps
- bitrate_kbps
- bits_per_pixel
- rtsp_url
- webrtc_url
- hls_live_url

Preserve the original values where appropriate.

Do not fabricate missing values.

---

# 11. Unknown Metadata

Some Sentinel cameras may report values such as:

codec = ""

width = 0
height = 0
fps = 0
bitrate_kbps = 0
bits_per_pixel = 0

while:

live = true

This MUST NOT automatically invalidate the camera.

Treat such values as:

UNKNOWN / UNAVAILABLE

where appropriate.

Do not replace them with guessed values such as:

25 FPS
1920×1080
H.264

Runtime stream probing belongs to Phase 2.

---

# 12. Sentinel Live Status

Preserve Sentinel's reported `live` value.

However:

sentinel_live

must remain conceptually different from:

stream_online

or:

stream_connection_status

Phase 1 only knows what Sentinel reports.

Do not attempt to verify the RTSP stream during this phase.

---

# 13. Stream URLs

Store the stream URLs supplied by Sentinel where available:

- rtsp_url
- webrtc_url
- hls_live_url

Do NOT connect to them.

Do NOT probe them.

Do NOT modify them unnecessarily.

RTSP processing begins in Phase 2.

If a URL is missing, treat it according to its optional/required role rather than automatically invalidating the camera.

---

# 14. HLS Relative URLs

If Sentinel returns a relative HLS URL:

- preserve the original value
- do not silently overwrite it
- if normalization requires an absolute URL, construct it using the configured Sentinel base URL
- preserve enough information to distinguish the original API value from any derived value

Do not introduce unnecessary URL rewriting.

---

# 15. Camera Metadata Validation

Validation must distinguish:

INVALID

from:

UNKNOWN

Example:

width = 0

may mean:

metadata unavailable

It does not necessarily mean:

invalid camera.

Examples of invalid values may include:

- missing camera ID
- unusable camera ID
- negative width
- negative height
- negative FPS

Validation must provide useful warnings where appropriate.

---

# 16. Database Schema

Create the minimum camera table/schema required for this phase.

Do not implement the complete future Sentinel database schema.

The camera entity should support the discovered camera information and future runtime metadata without mixing the concepts unnecessarily.

At minimum, the schema should support:

- camera ID
- Sentinel camera number
- name
- textual location
- Sentinel live status
- declared codec
- declared width
- declared height
- declared FPS
- declared bitrate
- declared bits-per-pixel
- RTSP URL
- WebRTC URL
- HLS URL
- created timestamp
- updated timestamp

Use appropriate nullable types for metadata that Sentinel may not provide.

---

# 17. Declared vs Runtime Metadata

Design the schema so that Sentinel-declared metadata is distinguishable from future runtime stream metadata.

For example:

Declared:
- sentinel_codec
- sentinel_width
- sentinel_height
- sentinel_fps

Future runtime:
- runtime_codec
- runtime_width
- runtime_height
- runtime_fps

Do not implement runtime stream probing in Phase 1.

If runtime fields are not needed yet, do not unnecessarily create them.

Do not overwrite declared metadata with guessed runtime values.

---

# 18. Database Migration

Create a proper database migration for the camera registry.

Do not manually create the table.

The migration must work against a fresh PostgreSQL/PostGIS database.

Verify that:

- migration applies successfully
- camera table exists
- camera ID is unique
- application can access the table

---

# 19. Synchronization

Implement camera synchronization.

Conceptually:

Fetch Sentinel Cameras
        ↓
Validate
        ↓
Normalize
        ↓
For each camera:
    existing?
        YES → UPDATE
        NO  → INSERT
        ↓
Return synchronization result

The operation must be idempotent.

Example:

First synchronization:
30 Sentinel cameras
→ 30 database records

Second synchronization:
30 Sentinel cameras
→ still 30 database records

Do not create duplicates.

---

# 20. Synchronization Safety

If Sentinel unexpectedly returns:

{
    "cameras": []
}

DO NOT automatically delete all existing cameras.

Treat an empty response as a potentially abnormal external response.

Existing camera records should remain unless an explicit deletion/reconciliation strategy has been implemented and justified.

---

# 21. Invalid Camera Records

If one camera record is malformed:

Do not automatically discard every other valid camera.

Prefer:

Valid camera A → process
Valid camera B → process
Invalid camera C → record warning
Valid camera D → process

The synchronization result should report invalid records.

---

# 22. Synchronization Result

The service should produce a useful result containing information such as:

- total received
- inserted
- updated
- invalid
- warnings

Example:

{
    "total": 30,
    "inserted": 30,
    "updated": 0,
    "invalid": 0
}

On a subsequent identical synchronization:

{
    "total": 30,
    "inserted": 0,
    "updated": 30,
    "invalid": 0
}

The exact update-count semantics may differ depending on implementation.

Do not claim an update occurred if the implementation actually skips unchanged records.

---

# 23. Camera API

Implement the camera registry API.

Required:

GET /api/cameras

It should return normalized camera information from the application's database.

Do NOT return raw Sentinel API responses directly.

---

# 24. Camera API Response

The response should expose useful normalized fields.

For example:

{
    "items": [
        {
            "id": "6",
            "number": 6,
            "name": "Camera 6",
            "location": "06 Timbavadi gate-Junagadh",
            "live": true,
            "codec": "hevc",
            "width": 1920,
            "height": 1080,
            "fps": 25.0
        }
    ]
}

Use the project's established API response conventions.

Do not expose secrets embedded in stream URLs.

---

# 25. Pagination

If the existing backend API conventions already support pagination, follow them.

Otherwise, keep the initial camera-list API simple.

Do not build an elaborate filtering/search system in Phase 1.

---

# 26. Optional Camera Detail API

Only implement:

GET /api/cameras/{camera_id}

if it is useful to the current architecture and consistent with the existing API design.

Do not expand the API unnecessarily.

---

# 27. Service Architecture

Maintain separation:

FastAPI Router
    ↓
Camera Service
    ↓
Camera Repository
    ↓
PostgreSQL

And separately:

Camera Service
    ↓
Sentinel Client
    ↓
Sentinel API

Do not make:

FastAPI Router
    ↓
Sentinel HTTP request
    ↓
Database

all inside one route handler.

---

# 28. Logging

Log:

- discovery started
- discovery completed
- number of cameras received
- number inserted
- number updated
- invalid records
- API failures
- synchronization duration

Do not log:

- passwords
- API tokens
- credentials
- secrets
- sensitive URL credentials

If a stream URL contains credentials, redact them before logging.

---

# 29. Testing Strategy

Create automated tests for:

## Sentinel Client

- successful response
- HTTP 4xx
- HTTP 5xx
- timeout
- connection failure
- malformed JSON
- missing cameras field

## Validation

- valid camera
- missing ID
- empty codec
- zero width
- zero height
- zero FPS
- zero bitrate
- negative width
- negative height
- negative FPS
- missing optional fields

## Synchronization

- first synchronization
- repeated synchronization
- new camera
- existing camera
- changed metadata
- invalid camera mixed with valid cameras
- empty Sentinel response
- database failure

## API

- GET /api/cameras
- camera list response
- database failure behavior
- invalid camera ID if detail endpoint exists

---

# 30. Testing the Real Sentinel API

Automated tests should use mocks rather than depending on the external Sentinel service.

However, perform a manual integration test against the actual Sentinel `/api/ingest` endpoint when the environment permits.

Record:

- number of cameras received
- number of valid cameras
- number of warnings
- synchronization result
- API response

Do not make automated CI tests dependent on the live external service.

---

# 31. Data Integrity Verification

After synchronization, verify:

1. Camera IDs are unique.
2. Number of database records is correct.
3. Repeated synchronization does not create duplicates.
4. Camera metadata is preserved.
5. Empty/zero metadata is not incorrectly converted into fabricated values.
6. Existing records survive an empty external response.
7. Invalid records do not corrupt valid records.

---

# 32. Do Not Implement Runtime Stream Verification

This is critical.

Phase 1 MUST NOT determine whether an RTSP stream actually works.

For example:

Sentinel:

live = true

means:

Sentinel reports camera as live.

It does NOT mean:

Our application successfully connected to RTSP.

Actual stream verification belongs to:

Phase 2 — RTSP Ingestion.

---

# 33. Environment Compatibility

The implementation must work with the project's Windows development environment.

Do not require:

- Linux-only scripts
- Linux-specific filesystem paths
- systemd
- Kubernetes
- shell-only tooling

Docker-based infrastructure may continue to be used for PostgreSQL/PostGIS.

---

# 34. Security

Do not expose:

- database credentials
- Sentinel credentials
- API tokens
- internal exceptions

through the camera API.

If stream URLs contain sensitive authentication information, ensure they are not unintentionally exposed to unauthorized API consumers.

Follow the security rules already defined in `AI_RULES.md`.

---

# 35. Performance

Phase 1 does not require large-scale optimization.

However:

- use connection pooling appropriately
- avoid unnecessary database queries
- use bulk/upsert operations where justified
- avoid N+1 database behavior

Do not introduce Redis/Kafka/etc. for camera synchronization.

---

# 36. Implementation Process

Follow this exact sequence.

## Step 1 — Inspect

Inspect:

- repository
- existing backend
- database configuration
- migrations
- tests
- environment configuration

Identify what already exists.

---

## Step 2 — Design

Before coding, provide a concise plan covering:

- Sentinel client
- external DTO
- validation
- internal camera model
- database migration
- repository
- service
- API
- tests

If an existing architectural decision conflicts with the specification, identify it before implementation.

---

## Step 3 — Implement

Implement only Phase 1.

Keep changes focused.

Do not implement Phase 2 functionality.

---

## Step 4 — Test

Run all relevant automated tests.

Fix actual failures.

Do not skip failures without explaining why.

---

## Step 5 — Real Integration Test

If the Sentinel API is reachable, run a real `/api/ingest` synchronization test.

Verify the resulting database records.

---

## Step 6 — API Verification

Verify:

GET /api/cameras

returns cameras from PostgreSQL.

The API must NOT simply proxy `/api/ingest`.

---

## Step 7 — Documentation

Update:

- README where necessary
- relevant API documentation
- ADR if a significant architectural decision was made

---

# 37. Definition of Done

Phase 1 is complete only when:

- [ ] Sentinel client exists.
- [ ] Sentinel API URL is configurable.
- [ ] `/api/ingest` can be consumed.
- [ ] Sentinel responses are validated.
- [ ] Camera records are normalized.
- [ ] Camera IDs originate from Sentinel.
- [ ] Camera registry database table exists.
- [ ] Database migration works.
- [ ] Camera synchronization is idempotent.
- [ ] Duplicate cameras are prevented.
- [ ] Existing cameras are updated correctly.
- [ ] Invalid records do not corrupt valid records.
- [ ] Empty external responses do not delete all cameras.
- [ ] Sentinel `live` is kept separate from runtime stream status.
- [ ] Missing/zero metadata is handled as unknown where appropriate.
- [ ] RTSP streams are NOT processed in this phase.
- [ ] `GET /api/cameras` works.
- [ ] Automated tests pass.
- [ ] Real Sentinel integration has been manually verified where possible.
- [ ] No Phase 2+ functionality has been prematurely implemented.

---

# 38. Final Response Format

After implementation, respond using exactly:

## Implemented

Describe what was actually implemented.

## Architecture

Briefly describe:

Sentinel API
→ Client
→ Validation
→ Service
→ Repository
→ PostgreSQL
→ FastAPI

## Files Created/Modified

List relevant files.

## Database

Describe the migration and camera table.

## API

List implemented endpoints.

## Tests

List every test/check actually executed and its result.

## Sentinel Integration

Report the real `/api/ingest` verification result if performed.

## Data Integrity

Report:

- total cameras
- inserted
- updated
- invalid
- duplicates

Use actual measured values.

## Issues

List unresolved issues honestly.

## Next Phase

State:

**Phase 2 — RTSP Ingestion & Stream Processing**

Do not implement Phase 2 automatically.