# Noi documentation index

> A map of engineering and user documentation for the offline-first video player and look-development workstation. This page is navigation; each linked document must explain its own purpose, scope, status and technical contract.

## Start here

- [Repository overview](../README.md) — product scope, six workspaces, requirements and first launch path.
- [Architecture](../ARCHITECTURE.md) — shared asset/timecode model, action registry and runtime boundaries.
- [Documentation profile](DOCUMENTATION_PROFILE_V1.md) — Noi-specific requirements for self-contained media, UI and engineering pages.
- [Build status](../BUILD_STATUS.md) — current build and implementation evidence.
- [Windows build guide](../WINDOWS-BUILD-RU.md) — Windows-specific build notes.
- [Linux start guide](../LINUX-START-RU.md) — Linux-specific setup and launch notes.

## Product and interaction

- [Roadmap](ROADMAP.md) — roadmap and capability-status distinctions.
- [Compact CineCore UI](COMPACT-CINECORE-UI.md) — workspace layout and feature-to-workspace mapping.
- [Interaction Pact](INTERACTION-PACT.md) — interaction and input recommendations; check each capability's implementation status before treating it as shipped.

## How to read technical pages

Identify the affected workspace (Player, Image, Look, Lens, Motion or Tools), then identify the execution layer: Tk/ttk desktop, FFplay/FFmpeg, native C++20 helper, local resources or optional host capability. Do not infer backend support from the presence of a control or a catalogue entry.

## Shared editorial contract

Use the [Ivan-VHS Unified Documentation and Semantics Standard v1.3](https://github.com/Ivan-VHS/DAK/blob/docs/standalone-visual-documentation-v1/docs/UNIFIED_DOCUMENTATION_STANDARD.md) together with the [Noi documentation profile](DOCUMENTATION_PROFILE_V1.md). Update this index when a major topic hub is added, moved or retired.


## Native processing core

- [Native studio core verification v1](NATIVE_STUDIO_CORE_VERIFICATION_V1.md) — bounded C++20 timecode, keyframe and RGB-scope behavior with explicit numeric limits and CTest evidence.
