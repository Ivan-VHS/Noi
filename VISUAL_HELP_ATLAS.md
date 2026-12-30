# Noi — Visual Help Atlas

> A quick visual guide to offline playback, picture review, look development, lens tools, motion, and diagnostics.

## At a glance

Noi is an offline-first desktop media player and look-development workstation. Its six workspaces are Player, Image, Look, Lens, Motion, and Tools. The native desktop frontend uses Tk/ttk and Canvas, with FFplay/FFmpeg for playback.

## Visual reference

![Noi visual atmosphere reference](noi-cinema-atmosphere.png)

This is a **visual atmosphere asset**, not a verified screenshot of the current running application. The placeholder artwork is available at [noi-cinema-placeholder.png](noi-cinema-placeholder.png).

## Review workflow

```mermaid
flowchart LR
  A[Open local media] --> B[Player and timeline]
  B --> C[Image adjustments]
  C --> D[Look and LUT review]
  D --> E[Lens and motion tools]
  E --> F[Snapshot and review notes]
  B --> G[Tools and stream diagnostics]
```

## Quick help

1. Start with [Quick start (RU)](БЫСТРЫЙ-СТАРТ-RU.md) or the platform-specific [Windows build guide](WINDOWS-BUILD-RU.md) / [Linux start guide](LINUX-START-RU.md).
2. Use [Feature matrix](FEATURE_MATRIX.md) to check what is implemented.
3. Read [Build status](BUILD_STATUS.md) before assuming a feature is ready.
4. Use [Support](SUPPORT.md) for reproducible playback, codec, or rendering issues.

## Useful links

[README](README.md) · [Quick start](БЫСТРЫЙ-СТАРТ-RU.md) · [Feature matrix](FEATURE_MATRIX.md) · [Build status](BUILD_STATUS.md) · [Support](SUPPORT.md)