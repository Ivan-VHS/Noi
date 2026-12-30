# Noi — Offline Playback and Look-Development Architecture

**Status:** Current product architecture and implementation boundary  
**Product centre:** One offline-first media-review workstation with a shared asset, playback and review state.

## Signature feature

Noi combines full-stage video playback with image looks, lens profiles, motion review and a single searchable Command Deck. Its defining workflow is **watch → inspect → shape the look → review → hand off**, without requiring a hosted service.

## One workstation graph

```text
Media input
   ↓
Asset identity + stream metadata
   ↓
Playback session + rational timecode
   ├── Player / transport / queue
   ├── Image adjustments
   ├── Look catalogue / LUT A-B-C
   ├── Lens profiles / focus assist
   ├── Motion / cadence / frame review
   └── Tools / Mods / Tracks / Review / System
            ↑
   Shared action registry + Command Deck
```

The six workspaces are views over one local application and its shared actions/catalogues. The Command Deck (Ctrl+K) searches the same action inventory used by visible controls; it is not a second command implementation.

## Ownership

| Component | Canonical responsibility |
|---|---|
| **Session and media model** | Asset identity, queue, playback state, source metadata, rational timecode and local review state. |
| **Playback adapter** | FFplay/FFmpeg/SDL process lifecycle, stream selection, seek and playback result reporting. |
| **Action registry** | Stable action identity and dispatch shared by workspaces, shortcuts and Command Deck. |
| **Look and lens catalogues** | Local LUT and optical-profile metadata and validation. |
| **Motion/review services** | Frame markers, timecode-aware review, keyframe helpers and bounded image-analysis requests. |
| **Tk/ttk + Canvas shell** | Current desktop presentation and interaction; it does not own media semantics. |
| **C++20 helper** | Selected bounded timecode, keyframe and image-analysis operations; it is not the current desktop renderer. |

## Runtime and data boundaries

- The current desktop frontend is Python/Tk/ttk with Canvas. Playback is provided by local FFplay/FFmpeg/SDL.
- The C++20 helper is a separate native capability used for selected operations; it does not make the current GUI a C++23/Vulkan renderer.
- LUTs, lens profiles and safe `.noi-mod` packages are local resources. Mod packages are data-only; they are not arbitrary code plugins.
- Optional neural scaling is an extension. A missing local provider/model is reported as unavailable; no model or hardware capability is fabricated.
- Media review may include ordinary audio/subtitle stream playback, but **audio production, synthesis, DSP, mastering and stem generation belong exclusively to VentuSample**.
- Pytyliki and OPlague may provide explicit evidence through versioned adapters; Noi does not duplicate their hardware or driver ownership.
- Local playback and review do not require accounts, hosted libraries, telemetry or cloud inference.

## Consolidation invariants

1. One asset/session identity is shared by every workspace.
2. One action registry drives buttons, shortcuts and Command Deck.
3. One timecode model drives seek, frame-step, markers and review.
4. Workspaces adapt shared services; they do not own parallel copies of media, LUT, lens or action state.
5. Capability availability is derived from the installed backend and validated evidence, never from a decorative control or catalogue entry.
6. The legacy Tk/FFplay path remains the current runtime until a replacement renderer has feature parity and independent release evidence.

## Verification

From a clean checkout, run the documented resource preparation, tests and release checks:

```sh
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

The native helper has its own CMake/CTest verification. The Linux release record in `BUILD_STATUS.md` contains the actual environment and previously recorded results; re-run CI for the exact PR head before treating those results as current.

## Canonical companion documents

- [Feature and maturity matrix](FEATURE_MATRIX.md)
- [Build and release evidence](BUILD_STATUS.md)
- [Documentation index](docs/README.md)
- [Compact CineCore UI](docs/COMPACT-CINECORE-UI.md)
- [Interaction Pact](docs/INTERACTION-PACT.md)

This document is the root architecture entry point. Capability details and maturity are owned by the linked contracts and tests; a feature catalogue or UI control alone is not implementation evidence.
