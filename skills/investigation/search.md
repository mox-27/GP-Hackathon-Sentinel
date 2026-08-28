# Investigation Search Skill

## Purpose

Allow investigators to search normalized vehicle/ANPR/intelligence events.

---

## Search Inputs

Support relevant filters such as:

- normalized plate
- partial plate where appropriate
- camera_id
- event_type
- start_time
- end_time
- confidence
- vehicle_class

---

## Primary Query

A common investigation query is:

plate
+
time range

Example:

GJ01AB1234
2026-08-27 10:00
to
2026-08-27 12:00

---

## Results

Return:

- event
- timestamp
- camera
- location
- track information
- plate
- confidence
- evidence references where available

---

## Pagination

Search results must be paginated.

Do not return unlimited historical results.

---

## Sorting

Default sorting should be deterministic.

For timeline queries:

timestamp ASC

For general searches:

timestamp DESC

Use explicit ordering.

---

## Time Range

Require bounded time ranges for expensive historical searches where appropriate.

Do not allow unrestricted full-database scans through normal APIs.

---

## Exact vs Partial Search

Exact plate search should be supported.

Partial plate search should be explicitly distinguished from exact matching.

Do not treat:

GJ01

as equivalent to:

GJ01AB1234.

---

## No Fuzzy Search by Default

Do not automatically perform fuzzy matching.

OCR uncertainty should be handled through explicit search/correlation mechanisms.

---

## Empty Results

An empty result is a valid response.

Do not treat it as an error.

---

## Security

Search results must respect authorization.

Investigators must not automatically gain access to all data.