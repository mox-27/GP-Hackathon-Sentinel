# Intelligence Performance Skill

## Purpose

Ensure event processing remains efficient as observation volume increases.

---

## Metrics

Measure:

- observations processed
- events generated
- duplicates removed
- correlation attempts
- successful correlations
- processing latency
- queue depth
- database latency

---

## Batch Processing

Where appropriate, batch database operations.

Avoid N+1 queries.

---

## Indexing

Important query dimensions may include:

- plate
- timestamp
- camera_id
- track_id
- event_type

Create indexes based on actual query requirements.

---

## Retention

Do not create unlimited event history without a retention strategy.

Retention belongs to system requirements.

---

## Scalability

Start with a single-process implementation if sufficient.

Do not add:

- Kafka
- Redis
- Elasticsearch

solely because event processing exists.

Measure actual requirements first.