# Backpressure Skill

## Purpose

Control what happens when video production is faster than downstream consumption.

---

## Core Relationship

Producer:

decoder

Consumer:

downstream processor

If:

producer_rate > consumer_rate

the system requires backpressure handling.

---

## Do Not Block Indefinitely

A decoder should not wait forever because the AI/downstream consumer is slow.

Blocking can cause:

- increasing latency
- buffer growth
- stale frames
- resource exhaustion

---

## Real-Time Priority

For real-time analytics:

freshness > processing every historical frame

Therefore, controlled frame dropping is acceptable.

---

## Example

Input:

25 FPS

Consumer:

5 FPS

Possible behavior:

25 FPS decoded
↓
bounded queue
↓
older frames discarded when necessary
↓
consumer receives recent frames

---

## Latency

Monitor:

frame_timestamp
vs
processing_timestamp

If latency continuously increases, the pipeline is overloaded.

---

## Backpressure Strategies

Possible strategies:

1. Drop oldest
2. Keep latest
3. Sample frames
4. Reduce decode rate
5. Reduce downstream workload

Start with a simple bounded-queue strategy.

Do not introduce complex adaptive control unless measurement justifies it.

---

## Isolation

Backpressure in Camera 6 must not block Camera 13.

Each camera should have independent buffering.

---

## Metrics

Track:

- queue depth
- dropped frames
- processing latency
- producer FPS
- consumer FPS

---

## Future AI

Phase 4 may introduce inference-specific frame sampling.

Phase 3 should provide the infrastructure without embedding AI-specific logic.