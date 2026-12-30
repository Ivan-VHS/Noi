#include "noi/media_kernel.hpp"

#include <limits>

namespace noi::native {
namespace {

constexpr std::uint32_t kMaxDimension = 16'384;
constexpr std::uint32_t kMaxRateNumerator = 1'000'000;
constexpr std::uint32_t kMaxRateDenominator = 1'001;
constexpr std::uint32_t kMinSampleRate = 8'000;
constexpr std::uint32_t kMaxSampleRate = 384'000;
constexpr std::uint16_t kMaxAudioChannels = 32;
constexpr std::uint64_t kNanosecondsPerSecond = 1'000'000'000ULL;

} // namespace

bool MediaKernelRate::valid() const noexcept {
    return numerator > 0 && denominator > 0 &&
           numerator <= kMaxRateNumerator && denominator <= kMaxRateDenominator;
}

bool MediaKernel::valid_media(const MediaDescriptor& media) noexcept {
    if (!media.has_video && !media.has_audio) {
        return false;
    }

    if (media.has_video) {
        if (media.width == 0 || media.height == 0 ||
            media.width > kMaxDimension || media.height > kMaxDimension ||
            !media.frame_rate.valid()) {
            return false;
        }
    }

    if (media.has_audio) {
        if (media.audio_sample_rate < kMinSampleRate ||
            media.audio_sample_rate > kMaxSampleRate ||
            media.audio_channels == 0 || media.audio_channels > kMaxAudioChannels) {
            return false;
        }
    }

    return true;
}

MediaKernelStatus MediaKernel::open(const MediaDescriptor& media) {
    if (!valid_media(media)) {
        return MediaKernelStatus::InvalidArgument;
    }

    std::lock_guard lock(mutex_);
    if (state_ != MediaKernelState::Empty &&
        state_ != MediaKernelState::Closed &&
        state_ != MediaKernelState::Failed) {
        return MediaKernelStatus::InvalidState;
    }
    if (generation_ == std::numeric_limits<std::uint64_t>::max()) {
        return MediaKernelStatus::GenerationExhausted;
    }

    ++generation_;
    media_ = media;
    position_frame_ = 0;
    state_ = MediaKernelState::Ready;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::play() {
    std::lock_guard lock(mutex_);
    if (!media_ || (state_ != MediaKernelState::Ready && state_ != MediaKernelState::Paused)) {
        return MediaKernelStatus::InvalidState;
    }
    state_ = MediaKernelState::Playing;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::pause() {
    std::lock_guard lock(mutex_);
    if (state_ != MediaKernelState::Playing) {
        return MediaKernelStatus::InvalidState;
    }
    state_ = MediaKernelState::Paused;
    return MediaKernelStatus::Ok;
}

std::optional<std::uint64_t> MediaKernel::frame_timestamp_ns_locked(std::uint64_t frame) const {
    if (!media_ || !media_->has_video || !media_->frame_rate.valid()) {
        return std::nullopt;
    }

    const std::uint64_t numerator = media_->frame_rate.numerator;
    const std::uint64_t denominator = media_->frame_rate.denominator;
    const std::uint64_t whole_frames = frame / numerator;
    const std::uint64_t remainder_frames = frame % numerator;
    const auto max_value = std::numeric_limits<std::uint64_t>::max();

    if (whole_frames > max_value / denominator) {
        return std::nullopt;
    }
    const std::uint64_t whole_seconds = whole_frames * denominator;
    if (whole_seconds > max_value / kNanosecondsPerSecond) {
        return std::nullopt;
    }
    const std::uint64_t whole_ns = whole_seconds * kNanosecondsPerSecond;

    // Bounds from MediaKernelRate::valid keep this intermediate below uint64_t.
    const std::uint64_t fractional_numerator =
        remainder_frames * denominator * kNanosecondsPerSecond;
    const std::uint64_t fractional_ns =
        (fractional_numerator + numerator / 2U) / numerator;

    if (whole_ns > max_value - fractional_ns) {
        return std::nullopt;
    }
    return whole_ns + fractional_ns;
}

std::optional<std::uint64_t> MediaKernel::frame_timestamp_ns(std::uint64_t frame) const {
    std::lock_guard lock(mutex_);
    return frame_timestamp_ns_locked(frame);
}

MediaKernelStatus MediaKernel::seek_frame(std::uint64_t frame, std::uint64_t expected_generation) {
    std::lock_guard lock(mutex_);
    if (expected_generation != generation_) {
        return MediaKernelStatus::StaleGeneration;
    }
    if (!media_ || (state_ != MediaKernelState::Ready &&
                    state_ != MediaKernelState::Playing &&
                    state_ != MediaKernelState::Paused) || !media_->has_video) {
        return MediaKernelStatus::InvalidState;
    }
    if (media_->duration_frames != 0 && frame >= media_->duration_frames) {
        return MediaKernelStatus::OutOfRange;
    }
    if (!frame_timestamp_ns_locked(frame)) {
        return MediaKernelStatus::Overflow;
    }

    position_frame_ = frame;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::accept_decoded_frame(std::uint64_t frame, std::uint64_t generation) {
    std::lock_guard lock(mutex_);
    if (generation != generation_) {
        return MediaKernelStatus::StaleGeneration;
    }
    if (state_ != MediaKernelState::Playing || !media_ || !media_->has_video) {
        return MediaKernelStatus::InvalidState;
    }
    if (media_->duration_frames != 0 && frame >= media_->duration_frames) {
        return MediaKernelStatus::OutOfRange;
    }
    if (frame < position_frame_) {
        return MediaKernelStatus::OutOfRange;
    }
    if (!frame_timestamp_ns_locked(frame)) {
        return MediaKernelStatus::Overflow;
    }

    position_frame_ = frame;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::stop() {
    std::lock_guard lock(mutex_);
    if (!media_ || (state_ != MediaKernelState::Ready &&
                    state_ != MediaKernelState::Playing &&
                    state_ != MediaKernelState::Paused &&
                    state_ != MediaKernelState::Failed)) {
        return MediaKernelStatus::InvalidState;
    }
    position_frame_ = 0;
    state_ = MediaKernelState::Ready;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::fail(std::uint64_t expected_generation) {
    std::lock_guard lock(mutex_);
    if (expected_generation != generation_) {
        return MediaKernelStatus::StaleGeneration;
    }
    if (!media_ || state_ == MediaKernelState::Empty || state_ == MediaKernelState::Closed) {
        return MediaKernelStatus::InvalidState;
    }
    state_ = MediaKernelState::Failed;
    return MediaKernelStatus::Ok;
}

MediaKernelStatus MediaKernel::close() {
    std::lock_guard lock(mutex_);
    if (state_ == MediaKernelState::Empty || state_ == MediaKernelState::Closed) {
        return MediaKernelStatus::InvalidState;
    }
    if (generation_ == std::numeric_limits<std::uint64_t>::max()) {
        return MediaKernelStatus::GenerationExhausted;
    }

    ++generation_;
    media_.reset();
    position_frame_ = 0;
    state_ = MediaKernelState::Closed;
    return MediaKernelStatus::Ok;
}

MediaKernelSnapshot MediaKernel::snapshot() const {
    std::lock_guard lock(mutex_);
    return MediaKernelSnapshot{state_, generation_, position_frame_, media_};
}

} // namespace noi::native
