#ifndef IVHS_NOI_ZIG_H
#define IVHS_NOI_ZIG_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
/* ABI v1: 0 success, 1 null output, 2 invalid layout, 3 allocation limit exceeded. */
uint32_t ivhs_noi_zig_abi_version(void);
uint8_t ivhs_noi_frame_bytes(uint32_t width, uint32_t height, uint32_t stride_pixels, uint32_t bytes_per_pixel, uint64_t max_bytes, uint64_t *out_bytes);
#ifdef __cplusplus
}
#endif
#endif
