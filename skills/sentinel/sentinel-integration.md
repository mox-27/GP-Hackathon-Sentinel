# Sentinel Integration Skill

## Purpose

Define how the Sentinel Gujarat Police platform is integrated into the application.

This skill applies to camera discovery and future Sentinel integrations.

---

# 1. Integration Principle

Sentinel is an external system.

The application must isolate Sentinel-specific implementation behind an integration layer.

Use:

Application
    ↓
Sentinel Integration Service
    ↓
Sentinel API

Do not spread Sentinel-specific HTTP calls throughout the application.

---

# 2. Camera Discovery

The initial Sentinel integration uses:

GET /api/ingest

The endpoint returns a JSON object containing:

{
    "cameras": [...]
}

The `cameras` array contains camera metadata.

---

# 3. External API Boundary

Create a dedicated Sentinel client/service.

Conceptually:

SentinelClient
    ├── get_cameras()
    └── validate_response()

The rest of the application should consume normalized domain objects rather than raw Sentinel JSON.

---

# 4. Configuration

The Sentinel API base URL must come from configuration.

Example:

SENTINEL_API_BASE_URL

Do not hard-code the production Sentinel URL in application logic.

---

# 5. HTTP Behavior

The integration must handle:

- successful response
- HTTP errors
- connection failures
- timeouts
- malformed JSON
- missing `cameras`
- malformed camera records

Use reasonable request timeouts.

Do not allow an external API request to hang indefinitely.

---

# 6. Synchronization

Camera synchronization must be idempotent.

Running discovery multiple times must not create duplicate camera records.

Example:

First synchronization:

30 cameras
→ 30 database records

Second synchronization:

30 cameras
→ still 30 records

---

# 7. External vs Internal Models

Do not use the raw Sentinel API response as the application's permanent domain model.

Separate:

Sentinel API Response
        ↓
Sentinel DTO / Adapter
        ↓
Internal Camera Model
        ↓
Database

This protects the application from future API changes.

---

# 8. Camera Identity

Use the Sentinel `id` field as the primary camera identifier.

Do not use:

- name
- location
- number
- RTSP URL

as the primary identity.

---

# 9. Missing Metadata

The Sentinel response may contain cameras where:

codec = ""
width = 0
height = 0
fps = 0
bitrate_kbps = 0

even when:

live = true

Therefore:

missing/zero metadata

does NOT automatically mean:

camera unavailable.

Runtime stream probing belongs to a later phase.

---

# 10. Stream URLs

The API may provide:

- rtsp_url
- webrtc_url
- hls_live_url

Store these as integration metadata.

Do not connect to or process the streams during Phase 1.

Stream processing belongs to Phase 2.

---

# 11. Error Isolation

A Sentinel API failure must not corrupt the existing camera registry.

If synchronization fails:

- retain existing valid data
- report synchronization failure
- log the reason
- do not delete all existing cameras

---

# 12. Logging

Log:

- synchronization started
- synchronization completed
- number of cameras received
- number inserted
- number updated
- invalid records
- external API failures

Do not log sensitive credentials.

---

# 13. Testing

Mock the Sentinel API for unit/integration tests.

Test:

- successful discovery
- empty camera list
- malformed response
- timeout
- HTTP error
- duplicate IDs
- missing optional fields
- zero metadata
- repeated synchronization

Use the real Sentinel API only for manual/integration verification where appropriate.

---

# 14. Phase Boundary

This skill does NOT implement:

- RTSP
- FFmpeg
- GStreamer
- WebRTC playback
- HLS playback
- AI
- ANPR
- tracking

Those belong to later phases.