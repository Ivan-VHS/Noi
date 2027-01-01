# Noi — Application Core & UI Reachability Map

## Product boundary

**One product:** Noi desktop application.  
**Canonical entry:** `application.py` → `app.py`.  
**Native shell:** Tkinter/ttk with the existing custom Canvas-based controls and media components.  
**Domain modules:** the existing Python media, color, look-development, playback, materials and integration modules.

The repository already has a single desktop entry point and a searchable Ctrl+K Command Deck. The deck is the canonical action registry; it includes base workflows plus commands generated from the live LUT, shader, lens, upscale, deinterlace, color, mod and workspace catalogs. Do not create a competing command list.

## Application kernel

The application kernel owns project/media lifecycle, service and filter registration, task dispatch/cancellation, playback state, settings, accessibility, recent items, module integration and operation/error reporting. Media/color/lookdev semantics stay in their domain modules.

## Implemented runtime foundation

The application kernel is implemented in application_kernel.py and integrated into the existing shell:

- A thread-safe service registry owns settings, media probing and the live playback adapter.
- A bounded two-worker executor handles background operations.
- Keyed tasks can replace and cancel obsolete work; each worker receives a cooperative cancellation token.
- Worker results and exceptions are transferred as data records. Only the Tk main thread drains those records and updates widgets.
- Local media metadata probing is the first integrated task. The ffprobe adapter terminates its child process on cancellation and enforces a hard timeout.

This is a real runtime foundation, not a declaration that every row in the reachability map is already wired or that all release gates have passed.

## Implemented command reachability\n\nThe native Command Deck is opened with Ctrl+K. It provides fuzzy search, recent actions, and direct callbacks to the same services used by the visible inspector workspaces. The current deck declares more than 70 base actions and appends catalog-driven families for time seek, playback speed, aspect ratio, zoom, rotation, sync, subtitle/audio offsets, volume, decoder modes, picture presets, LUT categories/entries, lens profiles, upscalers, deinterlacers, color modes, mods, shaders and accessibility.\n\n## Module-to-UI map

| Module | Main UI destination | Required reachable actions |
|---|---|---|
| Media Probe / Library | Media | Import, inspect metadata, classify and organize source media |
| FFmpeg Player | Viewer / Transport | Play, seek, inspect playback state and handle unavailable codecs |
| Color Pipeline | Color | Select and inspect color modes and pipeline state |
| Filters | Effects | Configure picture settings and apply/preview filter presets |
| Lookdev | Look Development | Browse LUTs, lens/deinterlace/upscale profiles and shaders |
| Materials | Materials Lab | Use native signal scopes, seek/fader controls and accessibility-aware widgets |
| AI Scale | AI Upscale | Discover backend capability, preview scale jobs and report provider state |
| Mods | Extensions | List, import, validate and remove user mods with clear scope |
| Study | Markers / Study | Create and browse study markers and saved references |
| Studio Fabric | Visual Lab | Reach visual-lab functions and timecode utilities |
| Hardware / Ecosystem | System / Integrations | Inspect hardware capability and integration readiness |
| Export / Release Gate | Export | Produce and verify final output receipts |

## Native rules

Keep the current Tkinter/ttk native desktop runtime and existing media components. No HTML/CSS/JavaScript runtime surface. Long media and AI tasks must not block the UI event loop; use cancellable background workers and marshal results to the UI thread. Missing external backends must appear as unavailable, not as fake success.

## Completion gate

Enumerate all public functions and presets in the imported modules, then bind every implemented user capability to a native page/action and test. Require real media playback, accurate timecode, filter parameter persistence, LUT/shader discovery, AI backend unavailable/error states, mod import validation, accessibility scaling, and a clean packaged launch.

## Application Kernel v2 integration

The Reaper composition root is reaper/noi_kernel.rpr. It composes lifecycle, media descriptor, frame lease, renderer, audio and scheduler policies. build_kernelled_studio_plan is the additive entry point for a normalized noi.media-descriptor.v2 record; the legacy playback plan remains available.

The native C++20 media lifecycle is compiled into noi_cinecore. It provides synchronized session state, monotonically increasing media generations, stale decoder-result rejection and checked rational frame timestamps. It does not own FFmpeg or Vulkan device objects.

| Boundary | Owner | Integration status |
|---|---|---|
| Playback policy and validation | Reaper modules | Added in kernel v2 |
| Session lifecycle and frame clock | native MediaKernel | Compiled native target; adapter binding remains a separate step |
| Demux/decode/audio output | FFmpeg/FFplay host | Active backend |
| Window and desktop UI | Python/Tk/ttk + Canvas | Active frontend |
| GPU resources and presentation | platform adapter | Host-negotiated; Vulkan is not assumed active |
| Neural inference | optional local backend | Enabled only when backend and model are verified |

The application must project FFprobe output into the versioned media descriptor before calling build_kernelled_studio_plan. Unknown capability values remain unavailable; no fake GPU, HDR, thermal or AI measurements are allowed.
