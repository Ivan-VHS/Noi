# Noi — Product Completion Profile (2027)


> **Portfolio baseline:** [Free Toolchain and Product Quality Standard — 2027](https://github.com/Ivan-VHS/Reaper/blob/docs/free-toolchain-standard-2027/docs/FREE_TOOLCHAIN_AND_PRODUCT_QUALITY_2027.md). The shared contract owns default free toolchains, release evidence and common security gates; this profile defines the product-specific implementation.
**Product boundary:** Offline-first desktop video player and look-development workstation. Preserve local operation, Tk/ttk desktop behavior, FFplay/FFmpeg playback integration, Pillow image processing and the bounded C++20 helper. Do not require a network account or remote service for the baseline path.

## Approved free stack
- Desktop/application: existing Python application and Tk/ttk; keep the declared minimum runtime while testing Python 3.15.3 as a forward-compatibility lane.
- Native helper: C++20, CMake 4.5.2, Ninja, CTest and Clang/GCC; preserve the current helper ABI.
- Media: FFplay/FFmpeg/FFprobe discovered from PATH or explicit configuration, with graceful handling when unavailable.
- Image pipeline: Pillow within the dependency/license policy; LUT and lens profiles remain local data assets.
- QA: Ruff, Pyright or mypy, pytest/Hypothesis, coverage.py, pip-audit, Bandit; clang-format, clang-tidy, ASan/UBSan for native helpers; Playwright only for any shipped browser surface, not as a replacement for desktop tests.

## Release gates
1. Install the package into a clean environment and launch the real desktop application without importing from the source working directory.
2. Test media open, probe, seek, pause/resume, frame navigation, playback error and clean shutdown with redistributable fixtures.
3. Verify the app remains usable with FFmpeg unavailable, unsupported codecs, corrupted media, offline networking and missing optional neural capabilities.
4. Validate image transforms, LUT files, lens manifests and color metadata against bounded schemas and golden image fixtures.
5. Test native helper timecode, keyframe and image-analysis behavior against exact vectors and cross-check it against the Python implementation.
6. Exercise command deck search/actions, workspace switching, configuration recovery, keyboard navigation, scaling and persistence on a clean user profile.
7. Test Windows and Linux package launch; include FFmpeg/Pillow third-party notices, license inventory, SBOM and SHA-256 artifact manifest.
8. Report optional upscaler/model absence separately; do not fail the core offline player because an optional capability is unavailable.

## Acceptance evidence
Store OS/Python/tool versions, codec/backend capabilities, fixture digests, test output, launch smoke-test result and package digest. A UI preview or an import-only test is not proof that playback and the installed desktop product work.
