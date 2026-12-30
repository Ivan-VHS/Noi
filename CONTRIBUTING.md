# Contributing

1. Keep playback controls connected to a real `FFmpegPlayer` command or a bounded local workflow. Do not reintroduce MPV IPC.
2. Keep FFmpeg filter recipes valid and verify them with actual `ffmpeg` CLI smoke tests when possible.
3. Do not label GLSL assets, AI models, HDR precision or hardware features as active unless the current playback/compositor backend executes them.
4. Keep user mods data-only and bounded; no arbitrary executable hooks.
5. Preserve offline-first behavior and zero telemetry.
6. Run `python -m pytest -q`, `python -m noi --self-check`, and `python -m noi --release-check` before packaging.

## Shared Ivan-VHS style contract

Apply the shared [Ivan-VHS / Infernal Systems Manifesto](IVAN_VHS_STYLE_MANIFESTO.md) and repository [AI context](SYSTEM_CONTEXT.prompt). This shared layer supplements, and never weakens, this repository's local architecture, safety, security, licensing, API/ABI, source-of-truth and verification requirements. Reuse existing capabilities before introducing new subsystems; keep side effects, resource limits and maturity evidence explicit; update tests and documentation with affected contracts.

## Local shared-style check

Run the contract guard directly with `bash scripts/validate_ivan_vhs_style.sh`. For automatic local execution, install the development-only pre-commit tool and activate the repository hook:

```sh
python -m pip install pre-commit
pre-commit install
pre-commit run --all-files
```

The same repository-contract guard runs in GitHub Actions. Pre-commit is a development tool, not an application/runtime dependency.
