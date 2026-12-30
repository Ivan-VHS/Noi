# Noi — Documentation Profile v1

> **Purpose:** make every Noi user and engineering document understandable on its own, with a clear description of the media path, supported environment, interaction and implementation limits.
>
> **Role:** repository-specific editorial profile. The shared normative rules live in [Ivan-VHS Unified Documentation and Semantics Standard v1.3](https://github.com/Ivan-VHS/DAK/blob/docs/standalone-visual-documentation-v1/docs/UNIFIED_DOCUMENTATION_STANDARD.md).

## Reader context

Noi is an offline-first desktop video player and look-development workstation. The active desktop frontend is Tk/ttk with Canvas, with FFplay/FFmpeg used for media playback; selected timecode, keyframe and image-analysis operations have a native C++20 helper.

## Facts every relevant page must keep explicit

- Identify the workspace or subsystem: Player, Image, Look, Lens, Motion or Tools.
- Distinguish the desktop UI, media backend, native helper, local resource library and optional host capability.
- State the exact input type, output type, stream or metadata field, unit and supported range wherever a control or processing step is described.
- Distinguish an available control from a backend operation that requires FFmpeg, a codec, a GPU or another host component.
- For playback and timeline behavior, document timebase, seek/frame-step semantics, queue behavior and what happens when a source is unavailable.
- For LUTs, lens profiles and image processing, describe applicability, ordering, color-space assumptions and known limitations; do not imply that a catalogue entry is a validated optical or colorimetric measurement unless it is.
- Keep platform requirements and exact launch commands current. Mark platform-specific features rather than implying parity.

## Recommended visual treatment

| Document subject | Useful visual |
|---|---|
| Media playback | Source → stream selection → FFmpeg/FFplay → display/output flow. |
| Six workspaces | Workspace matrix mapping tasks to controls and persistent state. |
| Image/look pipeline | Ordered processing chain with color-space and bypass points. |
| Lens/motion tools | Parameter table with units, ranges and supported input requirements. |
| Troubleshooting | Symptom / likely layer / check / recovery table. |

## Self-contained page pattern

1. At a glance: audience, workspace, platform and current status.
2. Requirements and starting state: media/backend prerequisites and supported inputs.
3. Control or subsystem contract: exact behavior, units, defaults and side effects.
4. Workflow: actions and visible expected results.
5. Limitations: backend, codec, hardware and platform dependencies.
6. Verification and troubleshooting: a reproducible check and common failures.

## Acceptance

- [ ] The page names the affected workspace and execution layer.
- [ ] The reader can distinguish UI availability from media-backend capability.
- [ ] Units, timebase, defaults, stream behavior and platform constraints are explicit.
- [ ] Resource counts are identified as catalog inventory, not quality certification.
- [ ] Screenshots are labeled as current captures, concept art or reference material.
