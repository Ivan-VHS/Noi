# Noi × HYR media job adapter v1

**Owner:** Noi media playback and visual processing  
**Consumer:** HopeYouRise frame/render export boundary  
**Status:** optional offline adapter contract; not a runtime dependency.

## Workload boundary

Noi can consume exported frame sequences, render captures or approved video assets for preview, indexing, conversion and analysis. HYR does not embed Noi, FFmpeg or a media editor. The game loop must not call long-running media operations synchronously.

## Job model

A media job declares input asset IDs, source generation, frame range, pixel format, dimensions, row pitch, transform/filter chain, output profile, deadline and cancellation token. Input/output buffers are host-owned. Limits are checked before decoding or allocating memory.

## Worker integration

The DAK host worker provider schedules offline work. Jobs are idempotent and publish results only after the complete output is validated. Partial output is discarded or stored under a temporary generation; media completion order cannot reorder gameplay events.

## Tests

Check malformed dimensions/pitch, frame-range overflow, unsupported pixel format, memory budget exhaustion, cancellation, output-generation mismatch and repeatable manifest ordering. The adapter is a CLI/schema boundary unless a concrete media authoring UX requires a separate Noi tool.
