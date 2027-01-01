#include "noi/reaper_provider.h"

#include <cassert>
#include <cstdint>

int main() {
    assert(noi_reaper_provider_abi_compatible_v1(NOI_REAPER_PROVIDER_ABI_VERSION) == 1U);
    assert(noi_reaper_provider_abi_compatible_v1(2U) == 0U);

    /* Real media-kernel validation: valid video+audio and audio-only descriptors. */
    assert(noi_reaper_media_validate_v1(1U, 1U, 1920U, 1080U, 30000U, 1001U, 48000U, 2U) == 0);
    assert(noi_reaper_media_validate_v1(0U, 1U, 0U, 0U, 0U, 0U, 48000U, 2U) == 0);

    /* Invalid media and malformed ABI booleans must fail closed. */
    assert(noi_reaper_media_validate_v1(0U, 0U, 0U, 0U, 0U, 0U, 0U, 0U) != 0);
    assert(noi_reaper_media_validate_v1(2U, 1U, 1920U, 1080U, 30U, 1U, 48000U, 2U) == -1);
    assert(noi_reaper_media_validate_v1(1U, 1U, 0U, 1080U, 30U, 1U, 48000U, 2U) != 0);

    /* The budget is computed by Noi's AdaptiveQualityPolicy, not reimplemented here. */
    assert(noi_reaper_frame_budget_microseconds_v1(60U, 1U) == 16667);
    assert(noi_reaper_frame_budget_microseconds_v1(0U, 1U) == -1);
    assert(noi_reaper_frame_budget_microseconds_v1(30U, 0U) == -1);
    return 0;
}
