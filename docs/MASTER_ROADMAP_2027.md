# Noi — Unified Master Roadmap 2027

**Document ID:** NOI-MASTER-ROADMAP/2.0.0  
**Role:** Offline-first media playback, visual look-development and review workstation.

## 0. Product authority and boundaries

This is the sole combined Noi roadmap. Noi is one local-first workstation, not a bundle of parallel GUI prototypes, not an audio workstation and not a video-generation/render farm. Its shared asset/session model, playback and review state underpin the Player, Image, Look, Lens, Motion and Tools workspaces; one action registry drives visible controls, shortcuts and the Ctrl+K Command Deck.

Current architecture is Python/Tk/ttk + Canvas desktop, FFplay/FFmpeg/SDL playback, FFmpeg picture controls and a bounded C++20 helper for selected timecode/keyframe/frame-analysis operations. The C++ helper does not make the GUI a C++23/Vulkan renderer. Reaper owns workflow/review policy; VentuSample owns audio creation, DSP, mixing, mastering and output; DIND owns production and render-job planning.

## 1. Current implementation baseline

Source documentation describes local-file and supported network-stream playback, queue, play/pause, seek, frame-step, speed, screenshots/fullscreen, audio/subtitle stream selection, playback volume and A/V delay; six workspaces; local settings/review markers; 399 registered actions; 150 generated LUTs across 15 categories; 27 optical-look profiles; and 33 bounded data-only .noi-mod packages.

Counts describe catalogues and registered actions, not proof that every shader, scope or analysis view is active in FFplay. LUT labels are not a physical lens simulation; a displayed image is not evidence of calibrated colour correctness. Hardware decode depends on FFmpeg build, OS and driver. HDR requires a tested decode→SDL→OS→display path. Optional AI scaling requires a compatible installed local provider and a real capability probe. Unknown GPU/VRAM/thermal/frame-time/dropped-frame values must remain unknown, never simulated.

## 2. Delivery roadmap P0–P7

**P0 Media inventory:** supported containers/codecs, FFmpeg providers, image/frame paths, LUT/lens profiles, local project formats and optional adapters. Gate: truthful capability registry and unsupported-format errors.

**P1 Playback reliability:** lifecycle, queue, seek/pause/resume, frame-step, timing, audio/video sync, focus changes, file changes and resource cleanup. Gate: repeatable media fixtures, seek accuracy, sync and shutdown tests.

**P2 Frame and image inspection:** bounded frame extraction, metadata, color range/space, raw pixels, LUT application and A/B/reference compare. Gate: deterministic raw-frame goldens separated from display grading.

**P3 Look-development provenance:** version LUT/lens profiles, source attribution, transform order, parameters, review notes and round-trip persistence. Gate: invalid/missing profile and reproducibility fixtures.

**P4 Motion and archive review:** cadence, frame markers, motion helpers, scene cuts and archive-oriented inspection with no fabricated metrics. Gate: golden frames, source/timecode identity and failure handling.

**P5 DIND/Ventu handoff:** consume rendered media and audio references via explicit manifests/checksums; keep render and DSP ownership outside Noi. Gate: source/asset provenance and offline handoff tests.

**P6 Advanced provider experiments:** native render graph/compositor, Vulkan-first prototype only behind optional provider, quality/restoration tools, local neural provider protocol, motion interpolation, reframing and calibrated monitoring. Gate: real provider, A/B fixtures, measured performance, reversible no-op fallback and platform-specific proof.

**P7 Release/privacy:** local-first packaging, bounded media parsers, dependency/license review, accessibility, offline clean-machine smoke and exact revision evidence. Gate: no unapproved upload, complete release receipt.

## 3. Native render graph decision

Do not replace the FFplay path until a native provider proves playback parity, A/V sync, seek semantics, format coverage, resource lifecycle, surface loss/recovery, platform coverage and measured performance. Candidate graph stages: demux/decode, colour conversion, optional processing, LUT/look, display transform, scopes/capture and presentation. Each stage requires an actual implementation and test material; GLSL assets alone are not active render passes.

## 4. Quality and intelligence subtracks

- Kalipso-ULT: sharpening/deconvolution, adaptive contrast, spatial/temporal denoise, deblocking, deringing, chroma cleanup, optional local super-resolution and film-restoration experiments. Gate: real filters/providers, reference footage, A/B review and artifact limits.
- Motion/archive: deinterlace/telecine, scene-aware interpolation, motion estimation, stabilization and cadence/jitter diagnostics. Gate: frame difference, motion continuity and anti-artifact defaults.
- Colour/HDR: explicit colour metadata, SDR/HDR transforms, ICC/display calibration, measured waveform/histogram/RGB parade/vectorscope/false-colour and clipping. Gate: reference charts and calibrated display; no label-only claim.
- Emperor's Gaze: safe-area, crop/aspect-ratio review and optional local subject-region detection. Batch reframing requires preview and confirmation.
- Subtitle/accessibility: optional local transcription/translation/timing, dialogue search, chapter markers, screen reader and accessibility testing.
- Power Arrangement: real provider-backed decode/render/inference capabilities and user-selected quality/balanced/battery profiles; never show simulated telemetry.

## 5. Shared data and application invariants

One asset/session identity shared across workspaces; one action registry; one rational timecode model; workspaces adapt shared services rather than duplicating media/LUT/lens state. Mods are bounded data-only packages, never arbitrary executable plugins. Local-first media is not uploaded unless a separately documented user-authorized provider is enabled. Failed decoding, unsupported formats and absent local models are explicit errors.

## 6. Cross-project integration

- Reaper: workflow policy, look/review state and typed adapter requests.
- FFmpeg/FFplay/SDL: current playback and supported picture operations.
- C++20 helper: limited bounded frame/timecode/keyframe operations.
- VentuSample: audio production and DSP; Noi only plays audio streams from media.
- DIND: video/animation plans and produced media; Noi reviews output and provides feedback artifacts.
- Builder-UPT: native helper and desktop build receipts; SAM: PR/release reconciliation.
- DAK: future OS session/window/device integration only when versioned native provider exists.

## 7. Integrated source register

- docs/ARCHITECTURE.md — single workstation graph, ownership and runtime boundaries.
- docs/ROADMAP.md — product vision, baseline, implemented scope and consolidated backlog.
- docs/PORTFOLIO_ROADMAP_2027.md — previous summary, now compatibility index.
- docs/FEATURE_MATRIX.md — feature-by-feature maturity.
- docs/BUILD_STATUS.md — build/release evidence and target limits.
- docs/FOCUSED_VIEWER_EXPERIENCE_V1.md and visual/look/lens documents where present — workspace experience and design detail.
- docs/VISUAL_HELP_ATLAS.md and docs/README.md — documentation and navigation index.
- README.md — supported stack, local-first model and verification entrypoints.

## 8. Verification

Run the existing self-check, Reaper workflow fixtures and pytest/native CMake suites listed by the current documentation. The exact release candidate must separately verify Python/Tk packaging, FFplay/FFmpeg provider availability, native C++ helper CMake/CTest, UI contract, local playback and offline behavior. A previously recorded Linux build status is not a new pass for the current PR head.

## 9. Maintenance

Every capability carries owner, installed provider, source path, status, target, acceptance test and evidence revision. Feature catalogues and workspace buttons cannot promote maturity. The FFplay route remains current until native parity proves a replacement. Keep media local by default and preserve VentuSample's exclusive audio/DSP ownership.

## 11. Complete legacy planning-source inventory

The following source paths were present in this repository tree when this master was rebuilt. Their requirements, decisions, lists, acceptance constraints and historical context are integrated in the master sections above. The files remain available as subordinate technical sources and provenance; their original status words are not implementation evidence. When a source changes, reconcile both the affected master requirement and this inventory.

- docs/ARCHITECTURE.md
- docs/ARCHITECTURE_2027_RU.md
- docs/BUILD_STATUS.md
- docs/NOI_KERNEL_ARCHITECTURE_V2.md
- docs/PRODUCTION_ARCHITECTURE.md
- docs/REAPER_FIRST_ARCHITECTURE_V1.md
- docs/RELEASE_TRUST.md
- docs/ROADMAP.md
- docs/VISUAL_HELP_ATLAS.md
- docs/design-system/ivan-vhs-project-profile.v1.json
