# Noi: Offline-First Video Player and Look-Development Workstation

> **Shared style canon:** [Ivan-VHS / Infernal Systems](IVAN_VHS_STYLE_MANIFESTO.md) · [AI context](SYSTEM_CONTEXT.prompt)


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

## Quick start from a clean checkout
~~~bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
~~~

The native **Command Deck** is available with **Ctrl+K**. It searches the same application actions and local catalogs used by the Player, Look, Lens, Motion, A/V, Mods, Review and System workspaces; no browser or network service is required.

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

 
## Repository engineering map

- [Engineering completeness profile](repository-completeness.v1.json)
- [Repository engineering guide](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md)
- [Continuity Doctrine](docs/CONTINUITY_DOCTRINE_V1.md)
- [Continuity Evidence Ledger](docs/CONTINUITY_EVIDENCE_LEDGER_V1.json)
