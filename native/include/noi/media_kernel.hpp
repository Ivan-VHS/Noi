#pragma once

#include <cstdint>
#include <mutex>
#include <optional>

namespace noi::native {

struct MediaKernelRate {
    std::uint32_t numerator{0};
    std::uint32_t denominator{1};

    [[nodiscard]] bool valid() const noexcept;
};

struct MediaDescriptor {
    bool has_video{false};
    bool has_audio{false};
    std::uint32_t width{0};
    std::uint32_t height{0};
    MediaKernelRate frame_rate{};
    std::uint64_t duration_frames{0}; // Zero means unknown duration.
    std::uint32_t audio_sample_rate{0};
    std::uint16_t audio_channels{0};
};

enum class MediaKernelState {
    Empty,
    Ready,
    Playing,
    Paused,
    Failed,
    Closed,
};

enum class MediaKernelStatus {
    Ok,
    InvalidArgument,
    InvalidState,
    StaleGeneration,
    OutOfRange,
    Overflow,
    GenerationExhausted,
};

struct MediaKernelSnapshot {
    MediaKernelState state{MediaKernelState::Empty};
    std::uint64_t generation{0};
    std::uint64_t position_frame{0};
    std::optional<MediaDescriptor> media{};
};

class MediaKernel {
public:
    MediaKernel() = default;
    MediaKernel(const MediaKernel&) = delete;
    MediaKernel& operator=(const MediaKernel&) = delete;

    [[nodiscard]] MediaKernelStatus open(const MediaDescriptor& media);
    [[nodiscard]] MediaKernelStatus play();
    [[nodiscard]] MediaKernelStatus pause();
    [[nodiscard]] MediaKernelStatus seek_frame(std::uint64_t frame, std::uint64_t expected_generation);
    [[nodiscard]] MediaKernelStatus accept_decoded_frame(std::uint64_t frame, std::uint64_t generation);
    [[nodiscard]] MediaKernelStatus stop();
    [[nodiscard]] MediaKernelStatus fail(std::uint64_t expected_generation);
    [[nodiscard]] MediaKernelStatus close();

    [[nodiscard]] MediaKernelSnapshot snapshot() const;
    [[nodiscard]] std::optional<std::uint64_t> frame_timestamp_ns(std::uint64_t frame) const;

private:
    [[nodiscard]] static bool valid_media(const MediaDescriptor& media) noexcept;
    [[nodiscard]] std::optional<std::uint64_t> frame_timestamp_ns_locked(std::uint64_t frame) const;

    mutable std::mutex mutex_{};
    MediaKernelState state_{MediaKernelState::Empty};
    std::uint64_t generation_{0};
    std::uint64_t position_frame_{0};
    std::optional<MediaDescriptor> media_{};
};

} // namespace noi::native
