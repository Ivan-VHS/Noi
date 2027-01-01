# Visual Pipeline Adoption — Noi

**Role:** look development, color pipeline, image/video review and reference grading.

## Adopted work

- Formalize the 150-LUT library around explicit input/output color-space metadata, transfer functions, gamut, bit depth, intensity and license provenance.
- Add non-destructive look stacks: source transform, exposure/white balance, contrast curve, split tone, creative LUT, film response, vignette and output transform.
- Provide before/after split view, wipe, side-by-side, scopes and metadata overlays. Preserve source pixels and keep original media read-only.
- Define HDR/SDR viewing paths with explicit tone-map selection (ACES/AgX or declared alternative) and clipping warnings.
- Add lens/optical profile metadata and annotate which effects are preview approximations versus render-quality operations.
- Create screenshot/reference comparison sets with the same frame, display transform and viewing conditions.

## Acceptance gates

1. Every LUT has validated metadata and deterministic application order.
2. Unknown or mismatched color spaces require explicit conversion or a warning.
3. Original media is never overwritten by a look-development action.
4. HDR export is only enabled for verified bit depth/container/transfer-function combinations.
5. Look settings can be serialized and reopened without hidden state.
