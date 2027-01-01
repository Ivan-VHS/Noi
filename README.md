<div align="center">
<p align="center"><img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" /></p>
<p align="center"><img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" /> <img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" /></p>

# Noi — Offline-First Video Player & Visual Look-Development Workstation

**Review footage. Shape a visual look. Keep the whole workflow local.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Desktop-Python%20%2B%20Tk-171717?style=for-the-badge" alt="Python Tk desktop" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-f0c94a?style=for-the-badge" alt="FFmpeg and FFplay" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 helper" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Four languages" />
</div>

Noi is an offline-first desktop environment for reviewing footage and developing a consistent visual look. The current desktop frontend uses Python, Tk/ttk and Canvas; local video playback is provided through FFplay/FFmpeg. A native C++20 helper supports selected timecode, keyframe and image-analysis operations.

## Visual workflow

- **Player:** local footage playback on a full-stage 16:9 viewing surface with contextual controls.
- **Image:** image review and visual inspection tools.
- **Look:** a local library of 150 LUTs across 15 categories.
- **Lens:** 27 optical profiles for visual comparison and look development.
- **Motion:** tools and references for motion-oriented review.
- **Tools:** local review utilities and data-only mod packages.
- **Command Deck:** press **Ctrl+K** to search application actions and local catalogs.

## A focused local workflow

Open local media → review on the Player stage → inspect image and lens references → apply a look from the local library → use the Command Deck to reach tools → keep the work in local project data.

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

## Verify the installation

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

## Offline-first boundary

Playback and visual resources are designed for local workflows. The presence of optional integrations or future work areas does not imply that media is uploaded or that every proposed renderer is implemented. The current frontend and playback stack are documented above.

## Documentation

- [Build and release status](BUILD_STATUS.md)
- [Feature matrix](FEATURE_MATRIX.md)
- [Architecture](ARCHITECTURE.md)
- [Visual Help Atlas](VISUAL_HELP_ATLAS.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Maintainer

[ Ivan-VHS ](https://github.com/Ivan-VHS)

## Visual asset upscaling

This repository includes the optional [VHS Upscale Fabric workflow](upscaling/README.md) for bounded, offline image enlargement. Install its isolated dependency with `python -m pip install -r tools/requirements-upscale.txt`, then run `python tools/upscale_assets.py path/to/image.png --scale 2`. The repository profile and its schema are in `upscaling/`; original source assets are never overwritten.
