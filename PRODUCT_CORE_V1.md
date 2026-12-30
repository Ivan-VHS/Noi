# Noi — Offline Playback and Look-Development Workstation

**Document type:** Product Core contract v1  
**Status:** Architecture target and consolidation guide. Playback, media analysis and optional neural capabilities must retain their actual backend availability and maturity.

## Signature feature

Noi's defining feature is an **offline media-review workstation** that unifies video playback with look development, lens profiles, motion-oriented tools and local review utilities. Its native Command Deck searches the same actions and catalogs used by the workspaces.

## Canonical review flow

1. Open a local media asset and inspect its technical metadata.
2. Play and navigate through the shared timeline/timecode model.
3. Apply or compare local looks and LUT resources.
4. Select and review applicable lens/optical profiles.
5. Use supported motion, image-analysis and review utilities.
6. Save review state and local decisions in the canonical project/session model.
7. Export or hand off review information without requiring a hosted service.

## One workstation core

- **Media/session model:** owns asset identity, playback position, timecode and review state.
- **Playback adapter:** owns FFmpeg/FFplay/SDL integration and reports actual device/backend availability.
- **Look and lens catalogs:** own LUT and optical-profile metadata; presentation workspaces do not create duplicate catalogs.
- **Image/motion tools:** operate on shared asset and timecode contracts.
- **Command Deck:** indexes the same application action registry and catalog services as the Player, Look, Lens, Motion, A/V, Mods, Review and System workspaces.
- **Native C++ helper:** supplies bounded low-level operations through a defined interface; it does not become a second desktop application or claim to be the active GUI renderer.

## Integration rules

- Keep one media/session identity across playback and every review workspace.
- Treat a workspace as a view over shared services, not as an independent application with its own asset database.
- The Command Deck invokes existing registered actions; it does not implement parallel command behavior.
- Make optional upscaling or neural capabilities explicit and unavailable when no compatible local backend/model is installed.
- Preserve offline-first operation and do not require network access for local playback and look review.
- Keep media playback adapters separate from VentuSample's audio-production engine.

## Acceptance gates

- The same asset and timecode state are visible consistently across Player, Look, Lens, Motion and Review.
- Command Deck results resolve to the same action identifiers used by the visible workspaces.
- Missing FFmpeg or optional neural backends are reported explicitly without fabricated capabilities.
- Catalog resources are validated and indexed from one canonical source.
- The UI contract checks confirm workspace and command parity.
- Offline review workflows remain functional without a hosted service.

## Product boundary

Noi is an offline playback and visual look-development workstation. Its current frontend remains Tk/ttk with Canvas and FFplay/SDL playback; the repository does not claim a completed C++23/Vulkan desktop renderer or an installed neural upscaler by default.
