# HYR replay raw-frame review protocol v1

## Purpose

Noi reviews rendered output from a replay while preserving a clear boundary between engine evidence and creative look-development. A graded image can be useful for presentation, but it is not a substitute for the raw renderer output.

## Required review layers

1. **Replay identity:** replay SHA-256, format version, game/runtime/policy revisions, seed and tick rate.
2. **Simulation evidence:** checkpoint tick, expected digest and observed digest. CRC32 status is recorded separately and never called authentication.
3. **Raw frame:** source commit, output dimensions, pixel format, row pitch, renderer backend and raw pixel digest.
4. **Display transform:** LUT/grade, scaling, crop, overlays and display transfer. These are review metadata, not simulation inputs.
5. **Reviewer conclusion:** first failing tick or frame, reproducible steps and artifact references.

## Comparison rules

- Compare raw pixel buffers before creative transforms.
- Keep width, height, channel order, alpha policy and row pitch explicit.
- Do not compare encoded PNG/JPEG file hashes as though they were raw framebuffer hashes.
- A color-grade change must not alter the replay digest or simulation checkpoint.
- If two renderers produce different pixels while simulation checkpoints match, report a presentation divergence, not a simulation divergence.
- If the simulation checkpoint differs, preserve both raw outputs and identify the first divergent tick.

## Evidence labels

Use separate labels for replay-integrity, simulation-state, raw-render-output and display-transform. Never collapse them into a single “replay valid” badge.

## Status

This protocol defines the review workflow for future HYR replay media. It does not claim that a frame extractor, pixel comparator or automated visual-review job exists in Noi today.