# Noi: Offline-First Video Player and Look-Development Workstation

> A local desktop media application for video playback, visual review, image looks, lens profiles and motion-oriented tools.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Features
- Offline-first desktop video playback through FFplay/FFmpeg.
- A full-stage 16:9 player with floating timeline, transport and contextual drawers.
- Workspaces for Player, Image, Look, Lens, Motion and Tools.
- Local look-development resources: 150 LUTs across 15 categories.
- Lens and image resources, including 27 optical profiles.
- Safe data-only mod packages and local review utilities.
- A native C++20 helper for selected timecode, keyframe and image-analysis operations.

## Requirements
- Python 3.10 or newer.
- Pillow 10.4 or newer.
- FFplay from FFmpeg on PATH for media playback.
- A desktop environment supported by Tk/ttk.

The repository supports Windows and Linux source workflows. The active desktop frontend is Tk/ttk and Canvas with FFplay/SDL playback.

The six workspaces are **Player**, **Image**, **Look**, **Lens**, **Motion** and **Tools**. Queue, Command Deck, inspector and fullscreen remain fixed in the header. The lower transport is grouped by task: open/queue/review on the left, stream movement in the centre, speed/mute/volume on the right.

The queue and Tools drawer are examples of the advanced workspaces:

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for the consolidated roadmap and capability-status rules. See [`docs/COMPACT-CINECORE-UI.md`](docs/COMPACT-CINECORE-UI.md) for the layout map and the full feature-to-workspace matrix. The 50-point input/interaction recommendations are tracked in [`docs/INTERACTION-PACT.md`](docs/INTERACTION-PACT.md); rules that require a GPU compositor, native accessibility bridge or specialized hardware are explicitly marked rather than represented as completed.

### All player functions remain available

- **Player:** local file and URL open, playlist/queue, play/pause, previous/next item, seek, frame-step, playback speed, A/B loop, screenshot and fullscreen.
- **Image:** contrast, brightness, saturation, sharpen, denoise, banding reduction, presets, HDR/tone controls and source metadata.
- **Look:** 150 local LUTs across 15 categories, shader asset library, saved A/B/C picture arrangements.
- **Lens:** 27 optical profiles and focus assist.
- **Motion:** scaling profiles, deinterlacing, cadence and frame-review markers.
- **Tools:** 33 safe data-only mods, audio/subtitle stream selection, A/V sync and delay, ecosystem diagnostics and stream information.
- **Command Deck (`Ctrl+K`):** fuzzy-searchable inventory of 399 actions, with the three most recent commands, detailed seek/speed/aspect/zoom/rotation choices, hardware-decoder preferences, all LUTs and profiles, subtitles and accessibility options.
- **Compact interaction:** six workspaces collapse into a single menu below 1180 dp; a pinned inspector keeps the expanded navigation. Tooltips wait 400 ms, hover uses a damped spring, critical actions debounce at 50 ms, custom workspace presets persist, and Shift/Ctrl adjust fader precision.

The small set of always-visible controls is intentional; specialist actions are grouped in labelled workspaces and remain searchable. The UI is compact, not feature-trimmed.

## Visual and interaction contract

The graphite/champagne palette is semantic: champagne is reserved for active/focus states, while pending, warning, success and error each retain separate status roles.

- **Layer_Base:** native FFplay video surface, source-aspect fitted and full-bleed.
- **Layer_Overlay:** timecode OSD, seek preview, buffering and persistent errors.
- **Layer_Control:** header, metadata, seek, transport, volume and optional drawers.
- 44 px seek target with frame and nearby review-marker snapping; the timeline stays interactive when chrome is hidden.
- 2.4 s auto-hide in playback; pointer motion over the embedded video restores the UI.
- Perceptual dB volume fader, monospace timecodes, optional persisted source-frame counter (`Ctrl+Shift+F`), high-contrast option and reduced-motion behavior.
- Long source names are shortened in the middle so file extensions remain visible.
- Playback-state precedence is Error > Buffering > Paused > Playing.

## Playback engine and honest capability boundaries

FFplay / FFmpeg owns demux, decoding, video presentation, audio output and A/V synchronization. MPV is not used. Audio playback, track selection, volume and A/V sync remain in Noi; audio mastering, stems and production effects belong in VentuSample.

- HDR and hardware decoding depend on the actual FFmpeg build, GPU driver and display.
- AI scaling is enabled only when a compatible local backend is installed. Otherwise it is reported as unavailable.
- GLSL assets remain future compositor resources; the active FFplay renderer does not claim to execute them as live shader passes.
- GPU, VRAM, thermal and render-time metrics are not fabricated when no measured adapter exists.
- Scope previews are explicitly design previews, not live waveform/vectorscope telemetry.

## Native C++20 helper core

`native/` contains a dependency-light helper library for rational-frame timecode, keyframe evaluation and RGB scope analysis. Build and test it with:

```bash
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

The active desktop shell remains Tk/ttk with custom native Canvas controls; the C++20 helper library is not misrepresented as a complete GUI port.

## Run from source

### Windows

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe scripts/generate_looks.py
.\.venv\Scripts\python.exe scripts/generate_mods.py
.\.venv\Scripts\python.exe scripts/prepare_assets.py
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m noi
```

### Linux

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
~~~

## Verify the installation
~~~bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
~~~

The release check reports missing optional capabilities separately; an unavailable local neural upscaler does not mean that AI scaling is installed or enabled.

## Implementation boundaries
The current GUI is not a completed C++23/Vulkan desktop renderer. The native C++20 helper supplements the Python/Tk frontend; it is not the active GUI renderer. Playback uses the local FFplay/SDL path. Telemetry and hardware values are not invented when no measurement adapter is present.

## Documentation
- [Build and release status](BUILD_STATUS.md)
- [Feature matrix](FEATURE_MATRIX.md)
- [Architecture and implementation notes](ARCHITECTURE.md)
- [Security](SECURITY.md)

## Contributing and license
See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

## Visual help and quick reference

Open the [Visual Help Atlas](VISUAL_HELP_ATLAS.md) for a compact project overview, the relevant visual reference or screenshot, a workflow diagram, first steps, and troubleshooting links.


## Product visibility and creator growth

See the [Noi SEO, Google visibility, SERM, SMM, CRM and ROI playbook](docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md), [offline HTML audit tool](growth/search_visibility_audit.py) and [Google Sheets measurement workbook](growth/google_sheets_dashboard.gs). Noi is a local offline-first desktop app; its local media workflow is not presented as a public web service.
