<!-- Noi README · English · top-tier repository identity v1 -->
<div align="center">
<img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" />
<img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" />
<img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" />

# Noi — Offline-First Video Player & Visual Look-Development Workstation

**Review footage. Shape a visual look. Keep the whole workflow local.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Workflow-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper workflow and native media host" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-d4af37?style=for-the-badge" alt="FFmpeg and FFplay playback" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 media helper" />
</div>

## Overview

Noi is an offline-first media workstation. Reaper .rpr modules own application workflows, look-development policy, review state and tool orchestration; the native C++20 media kernel and FFmpeg/FFplay providers own frame analysis and playback. Any legacy desktop compatibility host is transitional and is not the target application runtime.

## Workspace capabilities

- Player: local footage playback on a full-stage 16:9 viewing surface with contextual controls.
- Image: image review and visual inspection tools.
- Look: a local library of 150 LUTs across 15 categories.
- Lens: 27 optical profiles for visual comparison and look development.
- Motion: tools and references for motion-oriented review.
- Tools: local review utilities and data-only mod packages.
- Command Deck: press Ctrl+K to search application actions and local catalogs.

## Local review workflow

Open local media → review on the Player stage → inspect image and lens references → apply a look from the local library → use Command Deck to reach tools → keep work in local project data.

## Quick start

Reaper CLI/runtime is required for .rpr workflows. FFplay from FFmpeg must be available on PATH for local playback. A supported native desktop host is required for presentation. Windows and Linux source workflows are supported.

```bash
reaper app.rpr
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Requirements

- Reaper CLI/runtime for application workflows.
- FFplay from FFmpeg on PATH for local playback.
- A supported native desktop host for presentation.

## Offline-first boundaries

Playback and visual resources are designed for local workflows. Optional integrations or future work areas do not imply that media is uploaded or that every proposed renderer is implemented. The current frontend and playback stack are the ones documented here.

## Architecture ownership

Reaper owns workstation workflows, look-development policy, review state and tool orchestration. C++20 and FFmpeg/FFplay own the qualified media/frame analysis and playback boundary. Native desktop presentation remains a host responsibility.

## Documentation

- [Build and release status](BUILD_STATUS.md)
- [Feature matrix](FEATURE_MATRIX.md)
- [Architecture](ARCHITECTURE.md)
- [Visual Help Atlas](VISUAL_HELP_ATLAS.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Verification

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Contributing and license

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>
