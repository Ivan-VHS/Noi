# HYR runtime v2 frame and graph review protocol

**Task:** `2027-01-01-hyr-reaper-runtime-expansion-v2`  
**Owner:** Noi — pixel review, playback and look-development.

## Review evidence

Capture the raw C17 ARGB8888 reference frame before grading. Record scene/tick digest, frame dimensions, pitch, pixel format, source SHA and output digest. Keep the raw reference and creative look-development copy separate.

## Frame graph review

- Every transient read must have one declared producer.
- A resource cannot be read and written by the same pass unless an explicit future access mode is added.
- A transient resource must not have multiple writers.
- All dependency IDs must exist and graph ordering must be acyclic.
- Presentation nodes do not imply a physical GPU backend.

## Particle and animation review

Compare deterministic emitter state and animation state by integer tick. Validate lifetime expiry, rational playback remainder and event order. Visual polish is evaluated separately from simulation correctness.

A passing Reaper descriptor test does not certify rendered pixels. A pixel digest match does not prove a production GPU path.
