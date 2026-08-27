# Camera Registry Skill

## Purpose

Maintain a normalized, persistent registry of cameras discovered from Sentinel.

---

# 1. Responsibilities

The camera registry is responsible for:

- storing discovered cameras
- updating changed metadata
- preventing duplicates
- preserving camera identity
- exposing camera information to the application

---

# 2. Data Flow

Sentinel
    ↓
SentinelClient
    ↓
Response Validation
    ↓
Camera Normalization
    ↓
Camera Registry
    ↓
PostgreSQL

---

# 3. Identity

Primary identity:

camera_id

The value originates from:

Sentinel `id`

Do not use:

- name
- location
- number
- stream URL

as the primary key.

---

# 4. Synchronization

Synchronization must be idempotent.

If camera exists:

UPDATE

If camera does not exist:

INSERT

Do not create duplicate records.

---

# 5. Metadata

Store Sentinel-declared metadata separately from runtime metadata where practical.

Declared:

- codec
- width
- height
- FPS
- bitrate
- Sentinel live status

Future runtime:

- actual codec
- actual resolution
- actual FPS
- actual bitrate
- connection status
- last successful frame

Do not mix these concepts.

---

# 6. Camera Status

Phase 1 should only track Sentinel-reported status.

Example:

sentinel_live = true

Do not call this:

stream_online = true

Runtime stream health belongs to Phase 2.

---

# 7. Synchronization Safety

If Sentinel returns an empty list unexpectedly:

Do NOT automatically delete every existing camera.

Treat this as a potentially abnormal synchronization result.

Require explicit logic before destructive synchronization.

---

# 8. Update Strategy

A synchronization operation should:

1. retrieve cameras
2. validate records
3. normalize records
4. upsert valid records
5. report invalid records
6. preserve existing records when appropriate
7. record synchronization result

---

# 9. Database

Use PostgreSQL.

Use appropriate indexes.

At minimum:

camera_id

should be indexed/unique.

---

# 10. Future GIS

The textual `location` field should be preserved.

Do not fabricate coordinates.

Latitude/longitude will be added when a reliable geographic source is available.

---

# 11. API

The backend may expose:

GET /api/cameras

Potential future operations:

GET /api/cameras/{camera_id}

GET /api/cameras/{camera_id}/status

However, only implement endpoints explicitly required by the current phase.

---

# 12. Testing

Test:

- first synchronization
- repeated synchronization
- changed camera metadata
- new camera
- missing camera
- duplicate IDs
- invalid records
- empty response
- database failure

---

# 13. Phase Boundary

Do not implement:

- stream connection
- stream health
- RTSP
- WebRTC
- HLS playback
- AI
- ANPR
- GIS coordinates