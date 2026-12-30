# Noi — Production Architecture and Runtime Contract

**Baseline:** 1.5.2 source line  
**Product:** one offline-first desktop application for video playback, look development and frame review  
**Status:** application-coordination foundation implemented; full production release remains gated by platform verification and the acceptance criteria below.

## 1. Product boundary

Noi is one desktop application, not a collection of independent frontends. The canonical entry remains application.py → app.py. The active shell is Python with Tk/ttk and custom Canvas controls. FFplay/FFmpeg owns media decoding, presentation, audio output and A/V synchronisation. The C++20 library supplies selected deterministic algorithms; it is not the active GUI renderer.

The runtime must not depend on HTML, CSS or JavaScript. UI composition, interaction, accessibility and window lifecycle stay in the maintained native desktop shell. Playback audio controls (stream choice, volume and A/V delay) remain part of video playback; audio mastering, effects, stems and production DSP remain outside Noi.

## 2. Runtime composition

    application.py
        |
        v
    app.py / NoiApp  -------------------- Tk main thread
        |                                      |
        |                                      +-- widgets, layout, input, drawers
        |                                      +-- _tick() drains worker completions
        |
        v
    ApplicationKernel
        +-- ServiceRegistry
        |      +-- settings
        |      +-- media_probe
        |      +-- playback (registered only after FFplay starts)
        |
        +-- bounded TaskExecutor (2 workers)
               +-- cancellation token per task
               +-- optional replacement key
               +-- completion queue (data only; never calls Tk)
        |
        +-- Domain modules
               +-- FFmpegPlayer / FFplay process adapter
               +-- ffprobe metadata probe
               +-- filters / color_pipeline / lookdev
               +-- mods / study / studio_fabric
               +-- optional local AI provider discovery
               +-- C++20 helper library

## 3. Application-kernel contract

ApplicationKernel is responsible for coordination, not media semantics.

- ServiceRegistry provides thread-safe named service registration, lookup, explicit replacement and removal.
- submit() runs work in a bounded executor and returns a task handle.
- A task may have a key. Submitting with the same key is rejected unless replace_key=True; replacement requests cancellation of the previous task.
- CancellationToken provides cooperative cancellation and a checkpoint exception.
- drain_completions() transfers a bounded batch of success, failure or cancellation records to the caller.
- close() rejects new work, cancels active work and shuts down the executor.

The current pool is deliberately small (two workers). This prevents opening many files or triggering repeated analysis requests from creating an unbounded number of worker threads. The UI polls at most 16 completion records on each normal update cycle. The queue is thread-safe; rendering remains owned by the Tk event loop.

Cancellation is cooperative. A worker must check its token between operations and pass cancellation into any long-running child-process adapter. A future that has already started cannot be force-killed safely by Python; adapters own bounded timeouts and process termination.

## 4. First integrated workflow: media metadata

When a local file is opened:

1. The UI updates the selected media identity and enters its buffering state.
2. The kernel replaces the active media-probe task, cancelling any obsolete probe.
3. The worker resolves the registered media_probe service and runs ffprobe without decoding or modifying the source file.
4. The probe checks cancellation while the child process runs. Cancellation terminates ffprobe; a hard timeout also kills it and drains its pipes.
5. A completion record is placed on the kernel queue. No worker code touches Tk.
6. The UI thread drains the record, checks the returned path against the currently selected path, and then updates metadata, the video viewport and the picture pipeline.

Remote streams do not invoke the local ffprobe metadata path. Probe failures return an unavailable metadata record rather than fabricated codec, colour or HDR facts. Superseded and cancelled results are discarded.

## 5. Domain ownership

| Area | Owner | Runtime boundary |
|---|---|---|
| Application lifecycle and composition | NoiApp + ApplicationKernel | Window lifecycle, service registration, task dispatch, completion handling and settings coordination |
| Playback and transport | FFmpegPlayer | FFplay process, seek, pause, stream selection, volume, A/V delay and playback monitoring |
| Media metadata | media_probe | Bounded ffprobe process; inspected source metadata only |
| Picture adjustments | filters + color_pipeline | Validated FFmpeg filter graph and selected colour modes |
| Looks and optics | lookdev + packaged assets | LUT/profile discovery and data-driven presets; no physical-lens claim from a label |
| Extensions | mods | Bounded data-only packages; no arbitrary plugin code execution |
| Review workflow | study + studio_fabric | Local markers, frame/timecode helpers and visual-lab operations |
| Optional AI | ai_scale | Local capability discovery; unavailable until a compatible provider is detected |
| Native algorithms | C++20 noi_cinecore | Timecode, keyframe and RGB-sample utilities; no GUI or media decoding claim |
| Workflow contracts | Reaper .rpr sources | Declarative source contracts until a tested runtime adapter is connected |

Noi does not clone sibling repositories or assume their processes are installed. Cross-project features require a documented protocol, capability check, version negotiation and a local fallback where appropriate.

## 6. Lifecycle and failure policy

### Startup

Load validated settings, create the kernel, register settings and metadata services, build the single Tk shell, initialise FFplay and register the playback service only after the player starts successfully.

### Runtime

Keep widget and application state on the main thread. Long-running work must have a bounded worker count, cancellation path, timeout and structured result. A task failure is logged and surfaced as an unavailable capability; it must not be converted into success-shaped data. Media results are applied only when their source identity still matches the selected item.

### Shutdown

Mark the UI as closing, cancel kernel tasks, stop animated Canvas surfaces, persist safe user settings, stop the FFplay process and destroy the root window. Kernel shutdown is non-blocking from the UI thread; child adapters must terminate promptly on cancellation.

### Error handling

- Missing FFplay: keep the shell usable and show the media runtime as unavailable.
- Missing ffprobe: show unknown metadata rather than guessed values.
- Invalid settings: keep defaults and log the parsing failure.
- Invalid mod data: reject the import; never execute it.
- Missing AI or GPU capability: report unavailable; never synthesize metrics or claim inference.
- Unsupported codecs or filters: preserve the last valid playback/filter state and provide a diagnostic.

## 7. UI and accessibility contract

The media viewport remains the primary surface. Drawers and inspectors float above it without resizing the video stage. Native panels may use layered smoked-glass surfaces, translucent-looking fills, restrained blur/backdrop effects where the platform supports them, crisp edge highlights and depth shadows. Effects must remain readable, keyboard-operable and responsive to reduced-motion and high-contrast preferences. Unsupported blur is a graceful visual fallback, not a dependency.

Decorative scopes are not telemetry. GPU, VRAM, thermal, latency, dropped-frame, HDR-output and calibrated colour claims require a real provider, explicit units, provenance and a freshness timestamp.

## 8. Build, packaging and release gates

The maintained Python/Tk desktop runtime and native C++20 helper are tested separately. Every release candidate must pass:

1. Python syntax compilation and the complete unit/integration suite.
2. UI contract and asset self-checks.
3. Application self-check and release-gate checks.
4. Native CMake Release build and CTest.
5. Wheel payload inspection, Linux package inspection and a clean launch from the installed package.
6. Windows x64 packaging and launch on a Windows runner with Tcl/Tk, the complete FFmpeg runtime and Inno Setup.
7. Real playback fixtures covering audio/video streams, seek, pause/resume, subtitles, corrupted inputs and metadata timeout/cancellation.
8. A documented dependency/licence audit for the exact FFmpeg binaries distributed by each package.

A green source test suite is necessary but is not proof of calibrated HDR, GPU acceleration, display accuracy, screen-reader certification or hardware decode. Those claims require target-platform and target-hardware evidence.

## 9. Implemented in this milestone

- Explicit service registry for settings, media probing and the live playback adapter.
- Bounded two-worker task pool with task identities, replacement keys and cooperative cancellation.
- Thread-safe completion handoff; the UI thread owns all widget updates.
- Cancellation-aware ffprobe execution with a hard timeout and child-process termination.
- Local media metadata is the first real workflow routed through the kernel.
- Automated tests for service registration, task replacement, cancellation, failures, shutdown, concurrency limits and probe termination.

## 10. Remaining production gates

This milestone establishes the coordination foundation; it does not claim the entire application is already certified production-ready. Remaining gates include full current-commit CI evidence, repeatable package launch tests on supported Windows and Linux hosts, accessibility bridge validation, actual codec/seek recovery fixtures, exact FFmpeg redistribution review, and measured evidence before enabling any future GPU/HDR/AI claims.
