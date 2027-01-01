<!-- Noi README · English · top-tier repository identity v1 -->
<!-- Noi / editorial README identity 2027 -->
<div align="center">
<img src="docs/brand/readme-cover-2027.svg" alt="Noi editorial identity cover" width="100%" />
<h1>Noi — Offline-First Video Player &amp; Visual Look-Development Workstation</h1>
<p><strong>Review footage. Shape a visual look. Keep the whole workflow local.</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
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

- [Build and release status](docs/BUILD_STATUS.md)
- [Feature matrix](docs/FEATURE_MATRIX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Visual Help Atlas](docs/VISUAL_HELP_ATLAS.md)
- [Security](docs/SECURITY.md)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Verification

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Contributing and license

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](docs/CONTRIBUTING.md), [SECURITY.md](docs/SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>

## Visual identity and evidence

The cover is an editorial brand asset, not a screenshot of a running media player. A frame still must come from a real local file and a named application build; its media format, playback backend, color transform and capture environment should be recorded. LUT previews are library samples, not proof that a specific source frame was processed. Local-first behavior means media stays on the user-controlled host unless a separately documented feature explicitly says otherwise.

---

> 静中见影，简中见真。
