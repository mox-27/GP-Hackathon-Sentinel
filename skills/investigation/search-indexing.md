# Search Indexing Skill

## Purpose

Ensure historical intelligence queries remain efficient.

---

## Primary Dimensions

Index based on actual query patterns.

Likely candidates:

- normalized_plate
- timestamp
- camera_id
- event_type

---

## Composite Index

Consider composite indexes such as:

(normalized_plate, timestamp)

for common plate timeline searches.

---

## Time Queries

Time-range queries should use indexed timestamps.

---

## Avoid Over-Indexing

Do not create indexes for every column.

Each index has:

- storage cost
- write cost
- maintenance cost

---

## Query Verification

Use actual query plans where practical.

Verify that important queries use appropriate indexes.

---

## Pagination

Prefer cursor/keyset pagination for very large result sets where appropriate.

Offset pagination may be acceptable initially.

---

## Search Scalability

Start with PostgreSQL.

Do not introduce Elasticsearch/OpenSearch merely because search exists.

Only introduce a dedicated search engine if measured requirements justify it.