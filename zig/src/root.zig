const std = @import("std");

export fn ivhs_noi_zig_abi_version() callconv(.c) u32 {
    return 1;
}

/// Computes a bounded packed-frame allocation size. Stride is measured in pixels.
/// Status: 0 success, 1 null output, 2 invalid dimensions/stride, 3 limit exceeded.
export fn ivhs_noi_frame_bytes(
    width: u32,
    height: u32,
    stride_pixels: u32,
    bytes_per_pixel: u32,
    max_bytes: u64,
    out_bytes: ?*u64,
) callconv(.c) u8 {
    const destination = out_bytes orelse return 1;
    if (width == 0 or height == 0 or stride_pixels < width or bytes_per_pixel == 0) return 2;

    const row_bytes = @as(u64, stride_pixels) * @as(u64, bytes_per_pixel);
    if (row_bytes == 0 or @as(u64, height) > max_bytes / row_bytes) return 3;
    const total = row_bytes * @as(u64, height);
    if (total > max_bytes) return 3;
    destination.* = total;
    return 0;
}

test "frame byte count respects stride and channel width" {
    var bytes: u64 = 0;
    try std.testing.expectEqual(@as(u8, 0), ivhs_noi_frame_bytes(1920, 1080, 2048, 4, 16 * 1024 * 1024, &bytes));
    try std.testing.expectEqual(@as(u64, 8_847_360), bytes);
}

test "frame byte count rejects invalid layouts and allocation limits" {
    var bytes: u64 = 0;
    try std.testing.expectEqual(@as(u8, 2), ivhs_noi_frame_bytes(1920, 1080, 1280, 4, 100_000_000, &bytes));
    try std.testing.expectEqual(@as(u8, 3), ivhs_noi_frame_bytes(1920, 1080, 1920, 4, 1024, &bytes));
    try std.testing.expectEqual(@as(u8, 1), ivhs_noi_frame_bytes(1, 1, 1, 4, 4, null));
}
