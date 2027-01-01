# NOI look-development profile · CROWN//FOUR

CROWN//FOUR is authored as hard-edged 8-bit pixel art. NOI may inspect and
capture the DAK native renderer, but must not soften its output with cinematic
LUTs, blur, bloom, scanlines, film grain, antialiasing or chromatic aberration.

The logical frame is 320×200. Scale only by integer factors using nearest
neighbour; preserve the eight-color palette and alpha. Creative LUTs are not
baked into the runtime asset. A display-only preview LUT may be used for the
monitoring path but never exported with the game package.

PNG captures have EXIF/XMP stripped. Upscaled preview captures are not valid
source assets. The profile is a display/preservation contract; DAK remains the
owner of interactive game rendering.
