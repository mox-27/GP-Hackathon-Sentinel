# Frame Queue Skill

## Purpose

Define bounded frame buffering between stream decoding and downstream processing.

---

## Problem

Video decoding may produce frames faster than downstream processing can consume them.

Example:

Decoder:
25 FPS

Consumer:
5 FPS

An unlimited queue would continuously grow.

---

## Queue

Use a bounded queue.

Example concept:

Decoder
    ↓
[ BOUNDED QUEUE ]
    ↓
Consumer

---

## Queue Size

Queue size must be configurable.

Do not choose an extremely large queue simply to avoid dropped frames.

---

## Real-Time Principle

For real-time CCTV analytics, recent frames are generally more valuable than stale frames.

When the queue is full, prefer a documented strategy that prevents unbounded latency.

A common strategy is:

drop_oldest

or:

replace_with_latest

The exact strategy should be configurable where practical.

---

## Metadata

Dropping a frame must not corrupt metadata of remaining frames.

Every retained frame must preserve:

- camera_id
- stream_session_id
- PTS
- timestamp
- dimensions
- frame data

---

## Queue Metrics

Track:

- current depth
- maximum depth
- frames enqueued
- frames dequeued
- frames dropped
- time spent waiting

---

## Shutdown

The queue must support clean shutdown.

Consumers must not remain blocked indefinitely during application shutdown.

---

## Memory

Queue memory consumption must have a predictable upper bound.

Do not retain unlimited frame objects.

---

## Testing

Test:

- normal enqueue/dequeue
- full queue
- frame dropping
- consumer slower than producer
- shutdown while blocked
- multiple camera queues