# Noi — Product Vision & Roadmap

**Product:** Noi CineCore · **Current source line:** 1.5.2  
**Positioning:** local-first desktop video player and frame-review workspace.

## Product definition

Noi unites dependable video playback, picture adjustment, cinematic look development and frame-by-frame review in one desktop application. The video remains the primary surface; specialist controls live in task-oriented workspaces and a searchable Command Deck.

Noi is not an audio workstation or a bundle of parallel GUI prototypes. Playback-related audio controls remain part of the player; audio mastering, stems and production effects belong to the separate VentuSample workstream.

## Current architecture

| Layer | Implementation | Boundary |
|---|---|---|
| Desktop shell | Python 3.10+, Tk / ttk | One maintained application shell |
| Playback | FFplay / FFmpeg | Demux, decode, presentation, audio output and A/V sync |
| Picture pipeline | FFmpeg filter graph | Filters supported by the installed FFmpeg build |
| Look library | Generated Noi assets | 150 original LUTs across 15 categories |
| Optics | Filter-based profile catalogue | 27 named looks, not physical lens simulations |
| Mod protocol | `.noi-mod` data packages | 33 built-in packages; bounded JSON manifest, no executable payload |
| Native helper | C++20 / CMake | Supporting timecode/frame/scope utilities; not a replacement GUI |
| Workflow contracts | Reaper sources and JSON | Versioned interfaces; runtime execution depends on the Reaper compiler |
| Optional AI | Local provider protocol | Only enabled after a compatible provider passes capability probing |

## What is present in 1.5.2

- Local-file and supported network-stream playback through FFplay / FFmpeg.
- Queue, play/pause, seek, frame-step, speed, screenshots and fullscreen.
- Audio/subtitle stream selection, playback volume and A/V delay.
- Six workspaces: Player, Image, Look, Lens, Motion and Tools.
- Searchable Command Deck with 399 registered actions.
- Graphite/champagne semantic theme, responsive compact navigation and keyboard/accessibility preferences.
- 150 generated `.cube` looks, 27 optical-look profiles and 33 safe data-only mods.
- Media metadata inspection, local settings, review markers and source-frame counter.
- C++20 helper, Reaper contracts, packaging scripts and verification tools.

Counts describe catalogues and registered actions. They do not mean every shader or future analysis view is active in the current FFplay rendering path.

## Capability status

### Implemented in the current runtime

Playback and transport; queue; stream selection; volume and A/V sync; FFmpeg-backed picture controls; generated LUT and mod catalogues; bounded mod import; metadata inspection; review markers; settings; six workspaces; native helper build and smoke-test path.

### Conditional or platform-dependent

- Hardware decode depends on FFmpeg build options, GPU, driver and operating system.
- HDR depends on the complete decode → SDL → OS → display path. A UI label is not proof of HDR output.
- AI scale is available only when a compatible local backend is installed and passes Noi's real-time capability probe. Model weights are not bundled.
- Some platform integrations require a specific OS or host service.

### Design assets — not live runtime promises

- GLSL files are resources for a future compositor; the active FFplay path does not claim to execute them as live shader passes.
- Scope mockups are not measured waveform, vectorscope or RGB-parade telemetry.
- GPU, VRAM, thermal, frame-time and dropped-frame metrics require real measurement adapters. Unknown values stay unknown.
- Optical profile names describe authored filter approximations, not measured lens prescriptions or physical ray tracing.
- “666” is a product codename, not a bit-depth standard; no guaranteed FP16 output is claimed.

## Consolidated backlog

Historic Noi, Kalipso-ULT, Emperor's Gaze and Power Arrangement concepts are collected here as a staged roadmap instead of being mixed into shipped-capability claims.

### 1. Native render graph and compositor

Explore explicit decode, colour-conversion, processing and presentation stages; backend capability negotiation; Vulkan-first GPU experiments; zero-copy interop where supported; deterministic shader loading; safe software fallback; measured frame timing and VRAM budgets.

**Gate:** do not replace FFplay until playback parity, A/V sync, platform coverage and measured performance prove a clear advantage.

### 2. Kalipso-ULT detail and restoration

Candidate work: edge-aware sharpening, halo control, deconvolution experiments, adaptive local contrast, spatial/temporal denoise, deblocking, deringing, chroma cleanup, optional local super-resolution providers such as Real-ESRGAN or SwinIR, and film-scratch/dust/flicker repair.

**Gate:** every method needs a real provider/filter, reproducible test material, quality/performance evidence, A/B preview and safe no-op fallback. Algorithm names alone are not shipped features.

### 3. Motion and archive workflow

Explore deinterlace and inverse-telecine profiles, scene-cut-aware interpolation providers, motion-estimation and stabilisation experiments, cadence/jitter diagnostics and anti-artifact defaults that avoid synthetic-motion artefacts.

### 4. Colour, HDR and monitoring

Build explicit colour-space/transfer metadata reporting, display-aware SDR/HDR conversion, calibrated ICC support, measured waveform/histogram/RGB parade/vectorscope/false-colour tools, clipping analysis and an auditable LUT order/precision policy.

**Gate:** reference-grade monitoring requires calibrated displays and documented test patterns.

### 5. Emperor's Gaze — framing

Add safe-area guides, reversible crop proposals, aspect-ratio inspection and optional local subject/face-region detection. Batch reframing must offer preview and explicit confirmation.

### 6. Subtitle and accessibility intelligence

Explore optional local speech-to-text, subtitle translation/timing correction, searchable dialogue, chapter markers, HDR-aware subtitle profiles, screen-reader support and platform accessibility tests.

### 7. Power Arrangement — system and performance policy

Add verified decode/render/inference capability inventory, real GPU/VRAM/thermal/frame-time adapters and user-selected quality/balanced/battery profiles with graceful fallback.

**Gate:** never show simulated utilisation, temperature, VRAM or latency.

### 8. Library and review workflow

Explore persistent local libraries, playlists, bookmarks, review notes, scene/black-frame search, synchronised comparison, clip/still/report export and integrity-checked backup. Watch-party, social and remote-control ideas remain optional integrations.

## Delivery sequence

| Phase | Focus | Exit criteria |
|---|---|---|
| P0 — Foundation | CI, reproducible assets, packaging, docs and capability truth | Clean builds, tests, self-check and wheel verification pass on the supported matrix |
| P1 — Playback quality | FFmpeg discovery, recovery, stream metadata, seek and sync edge cases | Real media fixtures pass; unavailable features are explicit |
| P2 — Picture pipeline | Filter order, LUT preview, mod validation and A/B review | Deterministic tests and measured comparisons |
| P3 — Observability | Real decoder, renderer and hardware metrics | Every metric has source, unit, freshness and unavailable state |
| P4 — Optional providers | AI scale, motion and archive restoration | Provider tests, local/offline operation and reproducible benchmarks |
| P5 — Native compositor | GPU graph and zero-copy experiments | Playback parity, A/V sync, safe fallback and measured advantage |
| P6 — Workflow | Framing, subtitles, library and review exports | Accessibility, data integrity and user-confirmed destructive actions |

Phases are quality gates, not delivery-date promises.

## Security and ownership rules

- Local-first by default; no analytics or telemetry service is required.
- A `.noi-mod` archive contains exactly one root `manifest.json`; scripts, binaries, symlinks, path traversal and arbitrary shader uploads are not part of the format.
- Numeric parameters are finite and range-checked; unsupported operations are rejected.
- AI providers are opt-in and detected locally.
- Unknown hardware/display facts remain unknown.
- FFmpeg redistribution obligations must be checked against the exact binaries shipped by each distributor.

## Explicit non-goals

- No audio mastering, stems, production effects or audio-plugin host in Noi.
- No invented “666-bit” precision, guaranteed HDR, Dolby Vision certification or physical lens claims from a preset name.
- No simulated GPU/VRAM/thermal metrics.
- No parallel Qt, Slint, Avalonia or HTML application shells. Useful prototype ideas belong in the one maintained application.
- No forced cloud account, telemetry or silent upload of local media.

## Build and verify from source

Run from the repository root:

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m pytest -q
python -m noi --self-check
python -m noi --release-check
```

Native helper:

```bash
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

The current commit's GitHub Actions run is the authority for CI status. A historic source-archive report is not proof that the latest commit has passed.

## Related documents

- [Architecture and integration boundary](ARCHITECTURE_2027_RU.md)
- [Feature matrix](../FEATURE_MATRIX.md)
- [Verification record](VERIFICATION.md)
- [Interaction pact](INTERACTION-PACT.md)
- [Repository provenance](REPOSITORY_PROVENANCE.md)
- [Changelog](../CHANGELOG.md)
