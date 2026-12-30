# Noi Application Kernel v2

**Status:** Reaper policy modules and a bounded native lifecycle kernel are added in the integration branch. The current FFplay/FFmpeg playback path remains active until a native decoder and presenter pass separate qualification gates.

## Why this revision exists

The previous proposal mixed language syntax, GPU handle pseudotypes, operating-system ownership, decoder implementation and aspirational performance claims in one file. This design separates semantic policy from native execution.

- Reaper source defines versioned contracts, state-transition policy, media validation, capability negotiation and deterministic plan construction.
- Native C++20 owns synchronized lifecycle state, media-generation checks, frame-order validation and exact rational frame timestamps.
- FFmpeg/FFplay remains the active demux/decode/audio path. It is a negotiated backend, not a disguised Reaper-native decoder.
- Host adapters own actual GPU images, device handles, fences, audio callbacks, clock sampling and platform calls. Reaper carries opaque IDs, never fabricated native pointers.
- The Python desktop shell remains the active host and keeps the existing Tk/ttk and FFplay/SDL behavior.

## Kernel decomposition

| Kernel | Reaper source | Responsibility |
|---|---|---|
| Composition root | reaper/noi_kernel.rpr | Builds one validated application-kernel plan |
| Lifecycle | reaper/noi_kernel_state.rpr | Whitelisted transitions and generation policy |
| Media descriptor | reaper/noi_kernel_media.rpr | Validates streams, dimensions and exact rational frame rate |
| Frame lease | reaper/noi_kernel_frame.rpr | Checks owner and generation; host retains resource lifetime |
| Renderer | reaper/noi_kernel_render.rpr | Negotiates Vulkan/SDL, HDR, shaders and upscalers |
| Audio | reaper/noi_kernel_audio.rpr | Declares clock policy, bounded blocks and real-time callback rules |
| Scheduler | reaper/noi_kernel_scheduler.rpr | Declares frame deadlines, bounded queues and overload policy |
| Native lifecycle | native/include/noi/media_kernel.hpp | Thread-safe state machine and stale-result rejection |

## Execution flow

1. Probe the source with the existing FFmpeg host.
2. Project probe output into the versioned media descriptor.
3. Validate stream presence, dimensions, audio format and exact frame-rate rational.
4. Commit a new media generation only after the native kernel accepts the descriptor.
5. Negotiate renderer, audio output, scaler and shader executor from measured host capabilities.
6. Decode into host-owned frame resources. Transfer is accepted only for the matching generation and owner.
7. Schedule video against a monotonic deadline; keep audio callback work bounded and independent from UI/render locks.
8. Discard decoder or GPU completions from an obsolete media generation.
9. Record telemetry from actual measurements; unavailable GPU, thermal, decode and frame-time values remain unavailable.

## Hard invariants

- Source files are immutable during playback; reviews and exports produce derived artifacts.
- Rational FPS is carried as numerator/denominator and is never rounded for scheduling.
- A stale asynchronous completion cannot update a newly opened media session.
- An owner transfer is not complete until the backend confirms the synchronization/fence boundary.
- GPU, HDR, neural and shader support is enabled only after the host reports the specific capability.
- No allocation, blocking wait, UI lock or unbounded logging is permitted inside a real-time audio callback.
- Every queue has a finite depth. Backpressure is visible and counted.
- Determinism applies to policy decisions, state transitions and fixtures. GPU floating-point output is not claimed bit-identical across vendors.

## Native MediaKernel surface

MediaKernel provides open, play, pause, seek_frame, accept_decoded_frame, stop, fail, close and snapshot. Open validates media facts and increments a generation. Every asynchronous decoder completion carries that generation; stale completions are rejected. Frame timestamps are computed from the exact rational source rate with checked integer arithmetic.

The class does not own FFmpeg contexts or Vulkan handles. It is independently testable and can sit below the current FFplay adapter or a future native decoder.

## Explicit non-claims

This branch does not claim a completed Vulkan renderer, native FFmpeg decoder, neural inference engine, cross-vendor bit-identical shader output, zero-copy on incompatible hardware, or a fully native desktop frontend. Those require separate adapters and hardware/CI evidence. The active frontend remains Tk/ttk + Canvas with FFplay/SDL.

## Verification route

From a clean checkout, build the native target with CMake and run CTest. Then run the Python pytest suite, the Noi self-check and the release check. Run the Reaper conformance fixture with the Reaper CLI from the matching Reaper checkout using:

    python -m reaper --check tests/noi_kernel.rpr

That last command requires the Reaper toolchain installed in the environment. Source-presence validation is not a substitute for parser/type conformance.
