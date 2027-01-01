# Noi Noir player system-layer integration v1

**Application:** Noi 1.5.x  
**Canonical policy owner:** Reaper `reaper.media-render/v1`  
**Adapter:** `reaper/noi_noir_rendering.rpr`  
**Composition point:** `reaper/noi_pipeline.rpr`  
**Native helper:** `native/include/noi/frame_metrics.hpp`

## 1. Keep the active system intact

Noi remains the existing local desktop application:

- Tk/ttk is the active GUI shell.
- FFplay/FFmpeg owns demux, decode, audio output, A/V synchronization, playback and native SDL presentation.
- Reaper owns CineCore/Motion Review policy contracts.
- OPlague owns Visual Lab filter and codec evidence.
- Pytyliki owns read-only system inventory and measured diagnostics.
- The existing shader files are retained as shader assets; they are not active FFplay passes.

The Noir integration is additive. It does not introduce a second player, a competing window system, a copied decoder or a false Vulkan-renderer claim.

## 2. System-layer mapping

| Layer | Noi owner/integration | What is added or retained |
|---|---|---|
| Media decode and playback | FFplay/FFmpeg + CineCore | Existing demux/decode, audio, pause/seek, A/B and rational frame-rate intent remain authoritative. |
| Source metadata and timecode | FFprobe + CineCore | Preserve source transfer, primaries, bit depth, frame rate and HDR metadata when the probe provides them. Missing metadata stays unknown. |
| Color and look development | Visual Lab + `color_pipeline.py` | Existing LUT, filter and look-development path remains. HDR is a negotiated output state, not a checkbox guarantee. |
| Post-process | FFmpeg filter graph or a future qualified GPU presenter | Existing filter list remains active. GLSL assets stay source-only until a compatible presenter is verified. |
| Resource and GPU provider | Pytyliki/desktop host | GPU, surface, upload, shader, fence, device-generation and memory-budget operations are optional host capabilities. |
| Frame telemetry | Native C++20 helper + measured host adapter | Fixed-size CPU/GPU timing history and p95 calculation consume supplied samples only. |
| Adaptive quality | Reaper policy + Noi settings | Automatic changes are disabled without verified GPU timing and memory-budget observations. |
| UI and review | Existing Tk/ttk workspaces | Display actual backend availability and verified metrics; never invent utilization, VRAM or FPS. |

## 3. HDR and post-process admission

`noi_noir_render_contract` maps Noi preferences and host evidence to the shared Reaper schema.

- PQ/HLG output is marked active only when metadata and output profile match, the host has display enumeration/HDR metadata/surface capabilities, and the provider supplies an explicit verified output-mode receipt.
- Otherwise the contract reports an SDR fallback. It does not label the stream HDR merely because the input is HDR.
- Shader assets become provider-verified only when a named Noi GPU presenter and the required compile/pipeline/submit/fence/surface capabilities are all present, and the provider confirms that the shader runtime is verified.
- Every hardware claim is bound to a versioned host receipt with provider ID and generation. A stale or unversioned provider record cannot activate GPU/HDR features.
- GPU timing requires a verified timestamp provider. Memory-budget availability is separate.
- Adaptive quality requires both verified GPU timing and verified memory-budget data. CPU wall time is not used as a substitute for GPU time.
- Grain, chromatic aberration, vignette and exposure retain the shared Reaper numeric bounds.

The currently shipped FFplay/SDL host does not satisfy the custom-presenter contract. Therefore its shader state remains `source-only`, HDR remains provider-negotiated, and GPU metrics remain unknown unless a separate verified adapter supplies receipts.

## 4. Native timing helper

The C++20 `FrameMetricsProbe` is a bounded, allocation-free-on-record helper for timing values supplied by a qualified host. It computes nearest-rank p95 from a fixed history. Its quality controller uses the Reaper thresholds: downgrade above 95% of frame budget; upgrade only after 120 stable frames at or below 80% of budget; move one tier at a time.

The helper is single-thread confined. A future cross-thread adapter must publish samples through its own synchronized boundary. The helper does not read GPU clocks, query VRAM or change FFplay settings itself.

## 5. Verification

- `reaper/test_noi_noir_rendering.rpr` checks SDR defaults, denied/unverified HDR, provider-backed shader readiness and the no-fake-metrics rule.
- `native/src/smoke.cpp` exercises ring-buffer capacity, p95, invalid sample rejection and quality hysteresis.
- Existing `tests/test_ffmpeg_player.py` remains the acceptance path for actual FFplay arguments and filter-graph behavior.
- The native C++ helper is not represented as wired into the Python/Tk FFplay process until a versioned bridge and an end-to-end test exist.

A passing contract test is not evidence that a physical display is in HDR mode or that a shader was executed.
