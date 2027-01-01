# Noi visual review protocol for HopeYouRise VFX

Noi remains an offline-first footage and look-development workstation. This integration defines a review handoff, not a new renderer or an engine-side media dependency.

## Review inputs

- A local CPU reference-render capture or approved frame sequence.
- The exact HYR engine commit and VFX preset manifest hash.
- Tick rate, camera transform, particle capacity and emitter count.
- Per-capture active-particle peak and dropped-particle count.
- The authored look/LUT identifier and any local color-management settings.

## Review sequence

1. Open the capture from a local project path.
2. Inspect first, middle and final frames of each effect.
3. Compare the same capture with the effect enabled and disabled.
4. Check edge clipping, alpha blending, flicker, repeated patterns and motion readability.
5. Verify the dropped-particle counter and preset hash in the sidecar receipt.
6. Save a local review note; do not modify the source engine scene or silently replace the preset.

## Acceptance

A VFX shot is reviewable when its cue IDs, preset revision, engine revision and frame range are recorded; the effect can be disabled without changing gameplay state; and the visual remains legible at the intended output size. Noi does not certify the determinism or correctness of the underlying simulation.
