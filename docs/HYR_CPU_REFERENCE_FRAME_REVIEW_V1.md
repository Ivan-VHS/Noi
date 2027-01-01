# HYR CPU reference frame review v1

**Owner:** Noi visual review and look-development workstation  
**Source:** HopeYouRise CPU ARGB8888 reference renderer  
**Purpose:** assess deterministic frame output without confusing engine correctness with creative grading.

## Review package

Each review package should contain:
- HYR repository commit and renderer source revision;
- test-scene identifier, seed, tick, viewport and pixel dimensions;
- exact HopeYouRise engine commit and same-SHA CMake/CTest receipt, including the `hyr-minimal-game-smoke` result;
- output pixel format, row pitch and alpha convention;
- input asset identifiers and content digests;
- baseline image and candidate image digests;
- color-space/profile metadata and image-decoder version;
- a machine-readable comparison summary and the reviewer decision.

## Two distinct review lanes

### Engine conformance

Preserve raw CPU reference pixels. Compare dimensions, row pitch, alpha behavior, sprite order, clipping, texture sampling and pixel equality. For a deterministic same-build fixture, expected exact equality is preferred.

### Creative look-development

Apply LUTs, contrast, lens treatment or other display transforms only to a derived review copy. Keep the raw reference output immutable and identify every transform and profile. A visually attractive grade must never replace the conformance baseline.

## Comparison policy

Report exact pixel equality where expected, differing pixel count, maximum per-channel error, mean absolute error and spatial heatmap. Alpha is compared separately from RGB. Any tolerance must be declared with the test and justified by a specific conversion boundary; do not silently widen tolerance to hide a regression.

## Review workflow

1. Confirm the exact HopeYouRise engine revision and that its CTest consumer smoke test passed; this is build/API evidence only.
2. Generate the fixed HYR frame in a headless build.
3. Verify frame metadata and content digest.
4. Compare against the matching baseline.
5. Open the raw result in Noi for visual inspection.
6. Create a separate derived grade when needed and preserve its recipe.
7. Attach comparison metrics and screenshots to the review record.

## Boundary

Noi is a reviewer/player and look-development consumer, not a second game renderer or authoritative simulation. A screenshot or graded frame cannot certify physics determinism, GPU backend support or match-state correctness. Use headless state/replay fixtures for those claims.
