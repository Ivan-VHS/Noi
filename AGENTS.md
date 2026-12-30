# Repository-wide coding agreement — Noi

> **Shared engineering baseline:** Read [SYSTEM_CONTEXT.prompt](SYSTEM_CONTEXT.prompt) and [IVAN_VHS_STYLE_MANIFESTO.md](IVAN_VHS_STYLE_MANIFESTO.md) alongside this file. This file contains repository-specific rules; the shared context supplies the portfolio-wide workflow and ownership contracts. Preserve this repository's product role, local safety boundaries and authoritative APIs. Where a shared preference conflicts with a local safety, architecture, licensing or compatibility contract, the local contract takes precedence.

## Product scope

Noi is an offline-first video player and look-development workstation. Preserve local operation, native desktop behavior and a clear distinction between the UI, playback backend, codec integration and image-look tools.

## Engineering rules

- Inspect the existing source, architecture and CONTRIBUTING.md before changing playback, rendering, media import or configuration behavior.
- Preserve the documented offline-first path. Network-backed services must remain optional and explicit.
- Treat codec, demuxer, renderer and hardware-acceleration availability as runtime facts. Detect capabilities and report the actual backend; do not infer support from a file extension or configuration option.
- Keep mods bounded and data-only. Do not turn a data manifest into arbitrary code execution or an uncontrolled plugin loader.
- Preserve safe handling of paths, media metadata, untrusted files and resource limits. Make failure and fallback behavior visible.
- Audio production, DSP, synthesis, effects and sample authoring belong to VentuSample. Noi may play media within its documented playback scope but must not grow a separate audio-production engine.
- Prefer reuse of the existing playback and image-processing owners. Add an adapter only for a real integration boundary; do not create parallel media pipelines.
- Use native desktop interfaces and the project's existing build/runtime stack.

## Verification

Follow the exact setup, build, test and release instructions in CONTRIBUTING.md and the current source tree. Run the smallest relevant media/backend tests plus the documented repository checks. Record unavailable codecs, devices and hardware rather than treating them as passed tests.

## Change discipline

Keep changes focused, document compatibility and data-format changes, and update tests and user documentation with behavior. Never claim offline, codec, format or hardware support without evidence from the current implementation.
