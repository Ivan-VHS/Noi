# Potreby centred-voice review profile

Noi's role is offline media inspection and playback review. The Potreby phrase bank is a dual-mono programme: the left and right decoded samples are intended to be identical, keeping each spoken cue in the stereo centre.

## Review steps

1. Inspect the stream metadata and confirm 48 kHz, two channels and OGG Vorbis.
2. Decode a representative low- and high-register clip.
3. Compare left and right samples after decode; report the maximum absolute difference.
4. Review loudness and true peak before checking speech intelligibility.
5. Listen to the low/high comparison at matched perceived loudness.
6. Verify the cue remains centred when the player has no channel processing or spatialization enabled.

A metadata-only result is not proof of a centred decoded signal. If no trusted decoder is available, mark channel equality as not measured. Do not silently apply a pan correction to the source; that would change the reviewed artifact.
