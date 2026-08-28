# Investigation Performance Skill

## Purpose

Keep investigation queries responsive as historical data grows.

---

## Important Queries

Optimize:

- plate timeline
- camera timeline
- event search
- watchlist lookup
- alert lookup

---

## Indexes

Prioritize:

normalized_plate
timestamp
camera_id
event_type

---

## Pagination

Historical queries must be paginated.

---

## Time Limits

Prevent accidental queries over unlimited history.

---

## Database

PostgreSQL is sufficient initially.

Do not introduce a separate search engine without measurement.

---

## Metrics

Measure:

- query latency
- rows scanned
- result count
- database CPU
- database memory

---

## Load Testing

Test realistic:

- recent search
- 24-hour search
- 7-day search
- larger historical search

Do not claim production-scale performance without testing.