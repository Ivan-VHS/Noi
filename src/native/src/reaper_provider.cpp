#include "noi/reaper_provider.h"

#include "noi/frame_metrics.hpp"
#include "noi/media_kernel.hpp"

#include <cmath>
#include <cstdint>
#include <limits>

extern "C" uint32_t noi_reaper_provider_abi_compatible_v1(
    uint32_t requested_abi
) {
    return requested_abi == NOI_REAPER_PROVIDER_ABI_VERSION ? UINT32_C(1) : UINT32_C(0);
}

extern "C" int32_t noi_reaper_media_validate_v1(
    uint32_t has_video,
    uint32_t has_audio,
    uint32_t width,
    uint32_t height,
    uint32_t frame_rate_numerator,
    uint32_t frame_rate_denominator,
    uint32_t audio_sample_rate,
    uint32_t audio_channels
) {
    if (has_video > 1U || has_audio > 1U ||
        audio_channels > static_cast<uint32_t>(std::numeric_limits<std::uint16_t>::max())) {
        return -1;
    }

    noi::native::MediaDescriptor descriptor{};
    descriptor.has_video = has_video == 1U;
    descriptor.has_audio = has_audio == 1U;
    descriptor.width = width;
    descriptor.height = height;
    descriptor.frame_rate = {
        static_cast<std::uint32_t>(frame_rate_numerator),
        static_cast<std::uint32_t>(frame_rate_denominator)
    };
    descriptor.audio_sample_rate = audio_sample_rate;
    descriptor.audio_channels = static_cast<std::uint16_t>(audio_channels);

    noi::native::MediaKernel kernel;
    return static_cast<std::int32_t>(kernel.open(descriptor));
}

extern "C" int64_t noi_reaper_frame_budget_microseconds_v1(
    uint32_t frame_rate_numerator,
    uint32_t frame_rate_denominator
) {
    const noi::native::RationalRate rate{
        static_cast<std::int64_t>(frame_rate_numerator),
        static_cast<std::int64_t>(frame_rate_denominator)
    };
    const noi::native::AdaptiveQualityPolicy policy(rate);
    const auto budget_ms = policy.frame_budget_ms();
    if (!budget_ms.has_value() || !std::isfinite(*budget_ms) || *budget_ms <= 0.0) {
        return -1;
    }

    const double budget_us = *budget_ms * 1000.0;
    if (!std::isfinite(budget_us) ||
        budget_us > static_cast<double>(std::numeric_limits<int64_t>::max())) {
        return -1;
    }
    return static_cast<int64_t>(budget_us + 0.5);
}


#include "reaper/provider_sdk_v1.h"

static ReaperTypedStatus noi_frame_budget_handler(
    void *, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    if (arguments == nullptr || result == nullptr || count != 2U ||
        arguments[0].kind != REAPER_TYPED_U64 || arguments[1].kind != REAPER_TYPED_U64 ||
        arguments[0].as.u64 > UINT32_MAX || arguments[1].as.u64 > UINT32_MAX) {
        return REAPER_TYPED_INVALID_ARGUMENT;
    }
    const int64_t budget = noi_reaper_frame_budget_microseconds_v1(
        static_cast<uint32_t>(arguments[0].as.u64),
        static_cast<uint32_t>(arguments[1].as.u64));
    if (budget < 0) return REAPER_TYPED_HANDLER_ERROR;
    result->kind = REAPER_TYPED_I64;
    result->flags = 0U;
    result->as.i64 = budget;
    return REAPER_TYPED_OK;
}

extern "C" int32_t reaper_provider_register_v1(const ReaperProviderHostV1 *host) {
    static const ReaperTypedArgumentSpec args[] = {
        {.kind = REAPER_TYPED_U64}, {.kind = REAPER_TYPED_U64}
    };
    static const ReaperTypedOperationSpec operation = {
        .domain = "media", .name = "frame_budget_us",
        .abi_major = 1U, .abi_minor = 0U, .required_capabilities = 0U,
        .arguments = args, .argument_count = 2U,
        .result = {.kind = REAPER_TYPED_I64},
        .handler = noi_frame_budget_handler, .context = nullptr
    };
    static const ReaperProviderExportV1 provider_export = {
        .struct_size = static_cast<uint32_t>(sizeof(ReaperProviderExportV1)),
        .contract_suffix = "media.frame_budget_us",
        .domain = "media", .name = "frame_budget_us",
        .abi_major = 1U, .abi_minor = 0U, .effects = 0U,
        .operation = &operation
    };
    if (host == nullptr || host->struct_size < sizeof(*host) ||
        host->abi_version != REAPER_PROVIDER_SDK_ABI_VERSION ||
        host->identity == nullptr || host->register_export == nullptr)
        return REAPER_PROVIDER_SDK_ABI_MISMATCH;
    return host->register_export(host->context, &provider_export);
}
