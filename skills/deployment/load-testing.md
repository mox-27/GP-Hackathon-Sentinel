# Load Testing Skill

## Purpose

Measure real system capacity.

---

## Test Levels

Run controlled tests:

1 camera
3 cameras
5 cameras
10 cameras

---

## Duration

Short smoke test:

5 minutes

Longer stability test:

30+ minutes

Use longer tests when hardware/resources permit.

---

## Metrics

Collect:

- FPS
- latency
- CPU
- RAM
- GPU
- GPU memory
- dropped frames
- reconnects
- API latency
- database latency

---

## Success Criteria

Define measurable limits before testing.

Example:

- no uncontrolled memory growth
- no worker crashes
- bounded queue depth
- acceptable latency
- no repeated decoder failures

---

## Stress

Increase camera count gradually.

Stop when:

- resources saturate
- latency becomes unacceptable
- frame loss becomes excessive
- stability degrades

---

## Reporting

Produce a table:

| Cameras | FPS | CPU | RAM | GPU | Latency | Drops | Result |
|---------|-----|-----|-----|-----|---------|-------|--------|

---

## No Fake Results

Only report measurements actually collected.