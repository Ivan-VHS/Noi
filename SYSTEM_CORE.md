# Noi — System Core

**Canonical graph:** `.architecture/system-core.v1.json`  
**Schema:** `.architecture/system-core.v1.schema.json`  
**Validation:** `python tools/validate_system_core.py`

This repository is organized as a domain-owned modular monolith. The composition root coordinates the subsystems below; it does not reimplement their algorithms or absorb responsibilities owned by another project.

## Composition root

`composition` is the sole declared composition entrypoint. Every subsystem must be reachable through its dependency graph; cyclic dependencies are rejected.

## Owned subsystems

### `application-lifecycle`

Service registry, bounded work submission, cancellation and shutdown.

Sources: `application_kernel.py`

Verification: `tests/test_application_kernel.py`
### `media-descriptors`

Stream metadata, rational timestamps and media-generation validation.

Sources: `native/src/media_kernel.cpp`, `reaper/noi_kernel_media.rpr`

Verification: `tests/noi_kernel.rpr`
### `frame-and-render`

Frame leases, ownership, render-plan selection and host boundaries.

Sources: `reaper/noi_kernel_frame.rpr`, `reaper/noi_kernel_render.rpr`

Verification: `tests/noi_kernel.rpr`
### `scheduler-and-audio`

Bounded scheduling and audio coordination around the active playback backend.

Sources: `reaper/noi_kernel_scheduler.rpr`, `reaper/noi_kernel_audio.rpr`, `native/src/studio_core.cpp`

Verification: `tests/test_ffmpeg_integration.py`

## Lifecycle and evidence

Initial state: `cold`. Readiness is granted only after required dependencies complete their own initialization and verification. The validator checks module identity, dependency closure, cycle freedom, lifecycle references and the existence of every declared source and test file.

## Architecture authority

The system-core graph is the active source of subsystem ownership, dependency order, lifecycle and evidence references. Older numbered catalogues and rule registers are historical input, not independent backlogs or completion scores. A future capability belongs in the owning subsystem with a versioned contract and executable verification; it is not added as another top-level checklist item.

## Boundaries

- The composition root orchestrates owned modules; it does not duplicate their domain algorithms.
- Cross-repository capabilities are consumed through versioned contracts and explicit adapters, never shared mutable state.
- A declared capability is not evidence of execution, hardware access, safety, or production readiness.
