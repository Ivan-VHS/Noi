# Noi Zig frame-layout guard

This native module validates packed frame dimensions and calculates the required
buffer size from pixel stride and bytes per pixel. It rejects invalid layouts and
enforces a caller-supplied allocation ceiling before the media pipeline allocates.
It does not decode media or replace FFmpeg/Python processing.

Compiler: Zig 0.17.1 (stable). Run `zig fmt --check build.zig src/root.zig`,
`zig build test` and `zig build`. The C ABI is declared in
`include/ivhs_noi_zig.h`; the caller owns the decoded frame and allocation.
