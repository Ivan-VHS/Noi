# HopeYouRise editor viewport visual review v1

**Task:** 2027-01-01-hyr-zig-native-profile  
**Review owner:** Noi  
**Render owner:** HopeYouRise HYR C17 CPU reference path

## Purpose

Noi reviews captured editor frames and presentation consistency. It does not modify the authoritative HYR framebuffer, perform gameplay simulation or infer hardware-GPU support from the CPU reference output.

## Capture metadata

Every review capture records:

- exact HopeYouRise commit and editor build identifier;
- native library SHA-256 and editor ABI version;
- scene file SHA-256, world ID, tick and state hash;
- viewport width, height and row pitch;
- source pixel format ARGB8888 and output image format;
- color-space/alpha interpretation and capture timestamp;
- renderer label: cpu-reference;
- review tool/version and any presentation-only transform.

## Review steps

1. Load a fixed scene fixture and confirm the deterministic world hash.
2. Capture the CPU framebuffer before applying any creative display transform.
3. Verify that width, height and row pitch are consistent with the native surface descriptor.
4. Compare raw pixel bytes or their digest against the agreed reference fixture.
5. Review visible clipping, entity order, alpha handling and viewport scaling separately from raw byte equality.
6. Record any zoom, color-management or window-scaling step as a presentation transform; never overwrite the raw capture.
7. Keep the source frame and review result linked to the exact commit SHA.

## Failure classes

- byte mismatch: deterministic renderer regression candidate;
- correct raw bytes but changed display: presentation scaling/color-management difference;
- wrong dimensions/pitch: surface contract defect;
- missing scene hash or commit: invalid evidence;
- screenshot from a GPU path: a different renderer qualification record, not a substitute for the CPU reference baseline.

## Acceptance

A review is reproducible only when the scene hash, tick, viewport dimensions, pixel format, source commit and raw capture digest are present. The visual review report must not claim that the whole 2D/3D rendering pipeline is finished.
