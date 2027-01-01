<div align="center">
<p align="center"><img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" /></p>
<p align="center"><img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" /> <img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" /></p>

# Noi — Offline-First Video Player & Visual Look-Development Workstation

**Review footage. Shape a visual look. Keep the whole workflow local.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Workflow-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper workflow and C++20 media host" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-f0c94a?style=for-the-badge" alt="FFmpeg and FFplay" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 helper" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Four languages" />
</div>

Noi is an offline-first media workstation. Reaper `.rpr` modules own application workflows, look-development policy, review state and tool orchestration; the native C++20 media kernel and FFmpeg/FFplay providers own frame analysis and playback. Any legacy desktop compatibility host is transitional and is not the target application runtime.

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

- Reaper CLI/runtime for `.rpr` workflows.
- FFplay from FFmpeg available on `PATH` for local playback.
- A supported native desktop host for presentation.

The repository supports Windows and Linux source workflows. Reaper is the application logic authority; qualified native media and desktop adapters remain separately versioned.

## Quick start

From a clean checkout:

```bash
reaper app.rpr
```

## Verify the installation

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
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


Reaper owns workstation workflows, look-development policy, review state and tool orchestration; C++20 and FFmpeg own the qualified media/frame and playback boundary.

## Reaper-first architecture

Reaper (`.rpr`) is the canonical language for this repository's application logic, domain rules, workflow orchestration, validation, tests and developer tools. Native components are retained only for the documented platform, ABI, hardware, rendering, media or real-time boundaries. Python is not an accepted target dependency for shipped runtime or first-party tooling; remaining legacy paths are migration work and must be replaced behavior-first with parity evidence. See [Reaper-first architecture](docs/REAPER_FIRST_ARCHITECTURE_V1.md).


## Maintainer

[ Ivan-VHS ](https://github.com/Ivan-VHS)

<!-- REPO_LAYOUT_START -->
## Repository Structure

| Path | Description |
| :--- | :--- |
| `src/` | Source code, core runtime, modules, apps, and platform components (6 moved) |
| `tests/` | Tests, conformance suites, benchmarks, audits, and verification evidence |
| `docs/` | Documentation, translations, architecture specs, sites, and licenses (29 moved) |
| `scripts/` | Build manifests, automation scripts, packaging, deploy, and release tooling (31 moved) |
| `config/` | Configuration files, dotfiles, contracts, schemas, policies, assets, and layout map (`config/LAYOUT_MAP.json`) (27 moved) |
| `.github/` | GitHub Actions workflows and repository automation |

> Full path mapping from the previous layout is recorded in [`config/LAYOUT_MAP.json`](config/LAYOUT_MAP.json).
<!-- REPO_LAYOUT_END -->
