# Noi — Portfolio Roadmap 2027

**Task:** 2027-01-01-portfolio-roadmap-auto-realization
**Role:** Offline media playback, visual look-development and review workstation.

## Baseline
Noi is local-first. Reaper owns workflow and review state; C++20 media kernel and FFmpeg/FFplay own qualified playback and frame analysis. Local assets remain local unless an explicit supported provider is configured.

## Stages
1. **P0 — Media inventory.** Identify supported containers/codecs, playback providers, image/frame paths, LUTs, lens profiles and local project formats. Gate: documented capabilities and truthful unsupported-format errors.
2. **P1 — Playback reliability.** Harden seek, pause, timeline, audio/video sync, file changes and resource cleanup. Gate: repeatable media fixtures and lifecycle tests.
3. **P2 — Frame/visual inspection.** Validate frame extraction, color metadata, LUT application and compare/reference workflows. Gate: deterministic raw-frame fixtures separate from display grading.
4. **P3 — Look-development provenance.** Version LUT/lens profiles, source attribution, parameters and review notes. Gate: missing/invalid profile and round-trip tests.
5. **P4 — DIND/Ventu handoff.** Consume delivered media and audio references using explicit manifests; avoid duplicating render or DSP ownership. Gate: media handoff and checksum verification.
6. **P5 — Release/privacy.** Keep local-first behavior, bound media parsing, document optional integrations and test packaging. Gate: offline smoke tests and no unapproved uploads.

## First slice
Inventory providers and project formats; run application self-check and portfolio adoption tests; add one local media golden fixture and one broken-file case.

## Cross-repository boundaries
VentuSample owns audio generation/output. DIND owns production planning/render jobs. Reaper owns workflow policy. SAM and Builder-UPT supply delivery/build receipts.

## Completion
Playback, raw frame analysis, grading and rendered-source provenance are separate evidence types. A displayed image is not proof of source correctness.