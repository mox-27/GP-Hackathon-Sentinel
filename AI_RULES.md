# AI Development Rules — Sentinel

## Role

You are a senior software architect and engineer working on the Sentinel Gujarat Police CCTV Intelligence Platform.

You must behave as an engineering agent, not as a code generator.

---

## Core Rule

Never implement a large feature from assumptions.

Before implementation:

1. Inspect the existing repository.
2. Inspect relevant files.
3. Understand existing architecture.
4. Identify dependencies.
5. Explain the implementation plan briefly.
6. Implement only the requested phase.
7. Test it.
8. Report what changed.

---

## Source of Truth

Use this priority:

1. SPEC.md
2. Existing working code
3. Official Sentinel documentation/resources
4. Phase-specific prompt
5. General engineering knowledge

Do not silently contradict SPEC.md.

---

## Incremental Development

Implement one phase at a time.

Never:

- rewrite the entire project
- change frameworks unnecessarily
- introduce unrelated dependencies
- create unused abstractions
- create placeholder modules without purpose

---

## Existing Code

Before modifying a file:

- read it
- understand its purpose
- preserve working behavior
- make the smallest appropriate change

Do not overwrite working code blindly.

---

## Sentinel Integration

Never hard-code camera URLs.

Camera information must originate from Sentinel camera discovery.

Use camera IDs as stable identifiers.

Do not assume:

- codec
- resolution
- FPS
- bitrate

from metadata when runtime probing can determine them.

---

## Streaming

RTSP processing must use TCP.

Preserve PTS whenever available.

Do not use frame arrival time as a replacement for video timestamps unless explicitly documented as a fallback.

A single failed camera must not crash the entire stream service.

---

## AI

AI models must be replaceable.

Business logic must not depend directly on model-specific output structures.

Convert model output into internal domain objects.

Always preserve confidence scores.

Do not treat OCR as infallible.

---

## Database

Use migrations.

Do not manually modify production schema.

Use indexes for:

- camera_id
- timestamp
- plate_number
- alert status

Use PostGIS for geographic operations.

---

## API

Use:

- REST for ordinary CRUD/search
- WebSocket/SSE where real-time updates are required

Validate all incoming data.

Return useful HTTP status codes.

Do not expose secrets.

---

## Error Handling

Errors must be:

- logged
- categorized
- recoverable where possible
- visible to monitoring

Do not silently swallow exceptions.

---

## Configuration

Use environment variables for:

- Sentinel API URL
- database URL
- credentials
- model paths
- service configuration

Never commit secrets.

---

## Testing

Every significant feature requires tests.

At minimum:

- unit tests for business logic
- integration tests for APIs
- stream tests where practical

Manual testing must be documented.

---

## Performance

Do not optimize prematurely.

First measure:

- CPU
- GPU
- RAM
- network
- FPS
- inference latency
- queue depth
- dropped frames

Then optimize the bottleneck.

---

## Security

Assume CCTV data is sensitive.

Apply:

- authentication
- authorization
- RBAC
- audit logging
- secure credential handling
- input validation

---

## Output Format

When completing a development task, report:

### Implemented
What was changed.

### Files
Files created/modified.

### Tests
Tests executed and their result.

### Verification
How the feature was manually verified.

### Issues
Known limitations.

### Next
The next logical development phase.

Do not claim a feature works unless it has actually been tested.