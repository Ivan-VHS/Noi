# HYR Zig raw-pixel conformance review

**Task:** `2027-01-01-hyr-zig-native-profile`  
**Owner role:** Noi — offline media review, look-development and visual verification.

## Review modes

1. **Reference mode:** inspect the raw ARGB8888 buffer exactly as emitted by HYR's CPU reference renderer.
2. **Look-development mode:** apply optional creative transforms only to a separate review copy.
3. **Comparison mode:** compare deterministic input metadata and raw-pixel digests before any creative transform.

A creative grade must never overwrite the reference pixels or be presented as evidence of renderer correctness.

## Deterministic metadata

Record frame width, height, pitch, pixel format, scene/tick identifier, source commit and digest algorithm. Reject a digest comparison when dimensions, pitch, channel order or color interpretation differ.

The current Zig module supplies Q16.16/AABB conformance only. A Zig raw-pixel verifier is a future extension and must include boundary-size, stride and row-order fixtures.

## Runtime boundary

The HopeYouRise export does not require Python. Noi's own media workstation may retain its existing language-specific tools where they are independently owned and tested.
