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

## Camera and particle review inputs

The runtime expansion adds a group-follow camera rig and a fixed-capacity particle system. For pixel review, record camera target IDs, Q16.16 camera pose/zoom, deadzone/bounds profile, shake seed/tick and particle seed/emission config alongside the renderer revision.

Keep raw CPU ARGB8888 output as the conformance baseline. Camera smoothing and particles must be replayed from the same tick sequence and seed; any creative grade remains a derived review copy and cannot replace the exact pixel digest.
