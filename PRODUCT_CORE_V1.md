# Noi — CineCore Offline Review Workstation

**Signature feature:** a full-stage offline media player connected to Look, Lens, Motion and Review workspaces through one shared asset/timecode model and one searchable Command Deck.

## The recognizable workflow

**Open → Play → Inspect → Look → Review → Hand off.**

Noi is not a collection of unrelated media utilities. Every workspace operates on the same source identity, playback session, timecode and local review context. The Command Deck exposes the same registered actions as the UI.

## The product's defining modules

- **Player:** FFplay/FFmpeg/SDL playback, queue, transport and source metadata.
- **Image / Look:** image controls, local LUT catalogue and A/B/C comparison.
- **Lens:** optical profiles and focus-assist tools.
- **Motion:** cadence, frame stepping, timecode and review markers.
- **Tools / Review:** safe data-only mods, stream utilities and diagnostics.
- **Command Deck:** one searchable action registry shared with the visible workspaces.

## Canonical implementation authority

- [Root architecture](ARCHITECTURE.md) — current runtime, ownership and data flow.
- [Feature matrix](FEATURE_MATRIX.md) — implemented, engine-dependent and extension capabilities.
- [Build status](BUILD_STATUS.md) — build, test and release evidence.
- [Compact CineCore UI](docs/COMPACT-CINECORE-UI.md) and [Interaction Pact](docs/INTERACTION-PACT.md) — UI behavior and controls.

This file is the product-facing identity card, not a second implementation specification. The linked architecture, feature matrix and tests remain authoritative.

## Boundaries

The current GUI remains Python/Tk/Canvas and the playback path remains FFplay/SDL; the C++20 helper supplements selected operations. Noi does not claim a completed Vulkan desktop renderer or an installed neural upscaler. Ordinary video audio playback is supported separately from audio production: VentuSample remains the sole audio/DSP owner.

## Verification

`python -m pytest -q`, `python scripts/verify_ui_contract.py`, `python -m noi --self-check`, and `python -m noi --release-check`.
