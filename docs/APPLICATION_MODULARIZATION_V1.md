# Noi — Application Modularization v1

**Product boundary:** Offline-first video player and visual look-development workstation  
**Portfolio task:** `2027-01-01-application-modularization`  
**Status:** canonical target map created; source migration is not yet claimed complete.

## User-facing product

Keep the complete Noi experience intact. The canonical entry points are: app.rpr; reaper/noi_ecosystem.rpr; native desktop host. Internal modules are ownership boundaries within the product, not separately installed micro-apps.

## Canonical module ownership

| Module | Responsibility | Owns | Contract |
|---|---|---|---|
| `media-player` | Own offline media selection, playback state, seek and full-stage viewer behavior through the native media provider. | playback session, media position, playback controls | player host API |
| `image-review` | Own image import/view/inspection tools and source-linked visual review metadata. | image identity, inspection data, review annotations | image review contract |
| `look-library` | Own LUT catalog, look categories, apply/compare state and deterministic look metadata. | LUT metadata, look presets, look comparison | look profile schema |
| `lens-motion` | Own optical profile comparisons and motion-oriented review resources without changing source media. | lens profiles, motion references | lens/motion catalog contract |
| `media-kernel-providers` | Own frame analysis and native C++20 processing boundary plus FFmpeg/FFplay playback integration. | frame access, pixel analysis, provider state | native media API |
| `workstation-shell` | Present a single complete local-first workstation and route actions to the shared playback/review/look services. | navigation, command search, workspace state | workstation command API |

Implementation roots currently identified: `reaper/`, `src/`, `config/`, `tests/`. Machine-readable ownership is in `config/application-modules.v1.json`.

## Canonical data and compatibility

- Public APIs, ABI, schemas and stable identifiers remain canonical under their existing owners.
- Reaper application workflow APIs, native media kernel boundary and FFmpeg provider contracts remain canonical under their explicit owners.
- Local media references, LUT catalog metadata, lens profiles, motion/look presets, review markers and workspace records remain local and user-controlled.
- Player, image review, look, lens, motion and command-deck preferences share one workstation settings profile without duplicating catalog data.
- Recent files, playback position, review annotations, look comparisons and workspace history remain attached to project/media IDs.
- Media hash, FFmpeg/provider version, pixel format, color interpretation, LUT revision and capture provenance remain recorded.
- Legacy names are not guessed or deleted in the inventory phase. Discover actual entry points/callers before declaring an alias.
- Every discovered old path becomes a temporary thin facade to its canonical owner; no facade may duplicate data stores or business logic.

## Migration and cleanup

1. Inventory existing files, callers, data stores, settings, serialized formats, generators and launch paths.
2. Consolidate proven duplicate responsibility behind one canonical module API.
3. Route old launch/import/command names through temporary compatibility facades; migrate callers incrementally.
4. Verify parity across normal, boundary, failure, persistence, restart and recovery cases.
5. Delete superseded implementations only after no callers remain, consumer migration is complete, backups/rollback are tested, and builds/CI/docs/packages are updated.

No source code, assets, user data, settings, project history or supported workflows are deleted in this phase. See the [portfolio modularization standard](https://github.com/Ivan-VHS/Reaper/blob/main/docs/APPLICATION_MODULARIZATION_PORTFOLIO_STANDARD_V1.md) and [manifest schema](https://github.com/Ivan-VHS/Reaper/blob/main/schemas/application-modules.v1.schema.json).

## Existing local task-path compatibility

This repository's current local portfolio workflow still consumes `config/.portfolio/task.json`. It is retained as a temporary compatibility mirror of the canonical root `.portfolio/task.json`; its pre-migration content is archived under `config/.portfolio/history/`. Remove this path only after the workflow and all callers migrate and CI verifies the root path exclusively.
