#ifndef NOI_REAPER_PROVIDER_H
#define NOI_REAPER_PROVIDER_H

#include <stdint.h>

#if defined(_WIN32)
#  if defined(NOI_REAPER_PROVIDER_BUILD)
#    define NOI_REAPER_PROVIDER_API __declspec(dllexport)
#  else
#    define NOI_REAPER_PROVIDER_API __declspec(dllimport)
#  endif
#else
#  define NOI_REAPER_PROVIDER_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

#define NOI_REAPER_PROVIDER_ABI_VERSION UINT32_C(1)

/* Return 1 only when the caller and provider agree on the v1 ABI. */
NOI_REAPER_PROVIDER_API uint32_t noi_reaper_provider_abi_compatible_v1(
    uint32_t requested_abi
);

/*
 * Validate a media descriptor through Noi's actual MediaKernel::open path.
 * Return values are MediaKernelStatus values; -1 denotes malformed ABI flags.
 */
NOI_REAPER_PROVIDER_API int32_t noi_reaper_media_validate_v1(
    uint32_t has_video,
    uint32_t has_audio,
    uint32_t width,
    uint32_t height,
    uint32_t frame_rate_numerator,
    uint32_t frame_rate_denominator,
    uint32_t audio_sample_rate,
    uint32_t audio_channels
);

/* Return the native AdaptiveQualityPolicy frame budget in microseconds, or -1. */
NOI_REAPER_PROVIDER_API int64_t noi_reaper_frame_budget_microseconds_v1(
    uint32_t frame_rate_numerator,
    uint32_t frame_rate_denominator
);

#ifdef __cplusplus
}
#endif

#endif
