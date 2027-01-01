# Noi — Offline-First Video Player & Visual Look-Development Workstation

> A local desktop environment for video playback, visual review, image looks, lens profiles, motion tools, and organized media workflows.

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

Noi is an offline-first desktop application for creators who need a focused place to review footage and develop a consistent visual look. The current desktop frontend uses Python, Tk/ttk, and Canvas; local video playback is provided through FFplay/FFmpeg. A native C++20 helper supports selected timecode, keyframe, and image-analysis operations.

## Visual workflow

- **Video review:** local playback through FFplay/FFmpeg with a full-stage 16:9 viewing surface and contextual controls.
- **Workspaces:** Player, Image, Look, Lens, Motion, and Tools.
- **Look development:** a local library of 150 LUTs across 15 categories.
- **Lens references:** 27 optical profiles for visual comparison and look work.
- **Local resources:** data-only mod packages and review utilities.
- **Native helper:** selected timecode, keyframe, and image-analysis operations in C++20.
- **Command Deck:** press **Ctrl+K** to search application actions and local catalogs.

## Requirements

- Python 3.10 or newer.
- Pillow 10.4 or newer.
- FFplay from FFmpeg available on `PATH`.
- A desktop environment supported by Tk/ttk.

The repository supports Windows and Linux source workflows. The active interface is Tk/ttk and Canvas; it is not a completed C++23/Vulkan desktop renderer.

## Quick start

From a clean checkout:

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

The app and its local catalogs work without a browser or network service.

## Verify the installation

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

The release check reports unavailable optional capabilities separately. An optional local image-processing backend is not considered installed or active unless its required provider is present.

## Implementation boundaries

The native C++20 helper supplements the Python/Tk frontend; it is not the active GUI renderer. Video playback uses the local FFplay/FFmpeg path. Hardware values and telemetry are not fabricated when no measurement adapter is present.

## Documentation

- [Build and release status](BUILD_STATUS.md)
- [Feature matrix](FEATURE_MATRIX.md)
- [Architecture](ARCHITECTURE.md)
- [Visual Help Atlas](VISUAL_HELP_ATLAS.md)
- [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [License](LICENSE)

## Search terms

offline video player · desktop video review · LUT library · color look development · lens profile reference · creator media workstation · FFmpeg video playback · Tkinter media app · C++20 image analysis
