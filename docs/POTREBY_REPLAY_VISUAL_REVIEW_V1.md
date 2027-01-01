# Potreby replay and visual review v1

**Review owner:** Noi.  
**Simulation owner:** Potreby / DAK.  
**Renderer owner:** HopeYouRise.

## Required evidence layers

A review receipt keeps four evidence classes separate:

1. **Replay identity:** replay format version, replay digest, match seed, game/runtime/policy commits and tick rate.
2. **Simulation integrity:** checkpoint tick, expected state digest, observed state digest and CRC status. CRC detects accidental corruption; it is not authentication.
3. **Raw render output:** frame index, simulation tick, logical width/height, pixel format, row pitch, renderer/backend, source commit and raw pixel digest.
4. **Display transform:** LUT/grade, scaling, crop, overlays, color transfer and any editorial change.

## Comparison rules

Compare raw pixel buffers before color grading. Do not compare PNG/JPEG encoded file hashes as if they were raw-frame hashes. Matching simulation digests with differing pixels indicate a presentation divergence, not a simulation divergence. A differing simulation checkpoint must record the first divergent tick and preserve both source receipts.

A replay is not labelled “valid” from CRC alone. Report replay-integrity, simulation-state, raw-render-output and display-transform statuses independently.

## Offline-first behavior

Review should operate on local replay and frame artifacts. No raw gameplay capture or telemetry is uploaded by this contract. Exporting evidence requires an explicit user action and a declared destination.

## Limitation

This document defines the review protocol. It does not claim an automated replay frame extractor or pixel comparator exists until a tested provider and receipt are added.
