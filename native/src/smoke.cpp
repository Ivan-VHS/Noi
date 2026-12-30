#include "noi/media_kernel.hpp"
#include "noi/studio_core.hpp"

#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>

int main() {
    using namespace noi::native;

    const auto regular = format_timecode(1.0, {25, 1});
    const auto drop = format_timecode(60.06, {30'000, 1'001}, true);
    if (regular != "00:00:01:00" || drop != "00:01:00;02") {
        std::cerr << "timecode mismatch: " << regular << " / " << drop << '\\n';
        return 1;
    }

    const std::array<Keyframe, 2> keys{{
        {0, 0.0, Interpolation::Linear},
        {10, 10.0, Interpolation::Linear}
    }};
    if (std::abs(evaluate_keyframes(keys, 5) - 5.0) > 1e-9) {
        std::cerr << "keyframe interpolation mismatch\\n";
        return 1;
    }

    const std::array<Rgb8, 4> pixels{{
        {255, 0, 0}, {0, 255, 0}, {0, 0, 255}, {255, 255, 255}
    }};
    const auto scopes = analyze_rgb_samples(pixels, 16, 8, 8);
    if (scopes.sample_count != 4 || scopes.vectorscope_density.size() != 64) {
        std::cerr << "scope analysis mismatch\\n";
        return 1;
    }

    MediaKernel kernel;
    const MediaDescriptor media{
        true, true, 1920, 1080, {24'000, 1'001}, 240,
        48'000, 2
    };
    if (kernel.open(media) != MediaKernelStatus::Ok) {
        std::cerr << "valid media was rejected\\n";
        return 1;
    }

    const auto opened = kernel.snapshot();
    if (opened.state != MediaKernelState::Ready || opened.generation != 1) {
        std::cerr << "open must publish a new ready generation\\n";
        return 1;
    }

    const auto frame_24_timestamp = kernel.frame_timestamp_ns(24);
    if (!frame_24_timestamp || *frame_24_timestamp != 1'001'000'000ULL) {
        std::cerr << "rational frame timestamp mismatch\\n";
        return 1;
    }

    if (kernel.play() != MediaKernelStatus::Ok ||
        kernel.accept_decoded_frame(0, opened.generation) != MediaKernelStatus::Ok ||
        kernel.accept_decoded_frame(1, opened.generation) != MediaKernelStatus::Ok) {
        std::cerr << "playback or frame acceptance failed\\n";
        return 1;
    }

    if (kernel.accept_decoded_frame(2, opened.generation - 1) != MediaKernelStatus::StaleGeneration) {
        std::cerr << "stale decoder completion was not rejected\\n";
        return 1;
    }

    if (kernel.seek_frame(5, opened.generation) != MediaKernelStatus::Ok ||
        kernel.pause() != MediaKernelStatus::Ok ||
        kernel.stop() != MediaKernelStatus::Ok) {
        std::cerr << "seek/pause/stop lifecycle failed\\n";
        return 1;
    }

    const auto stopped = kernel.snapshot();
    if (stopped.state != MediaKernelState::Ready || stopped.position_frame != 0) {
        std::cerr << "stop must return the session to frame zero\\n";
        return 1;
    }

    if (kernel.close() != MediaKernelStatus::Ok) {
        std::cerr << "close failed\\n";
        return 1;
    }
    const auto closed = kernel.snapshot();
    if (closed.state != MediaKernelState::Closed || closed.generation != 2 || closed.media) {
        std::cerr << "close must invalidate the previous generation\\n";
        return 1;
    }

    const MediaDescriptor invalid{};
    if (kernel.open(invalid) != MediaKernelStatus::InvalidArgument) {
        std::cerr << "empty media descriptor was not rejected\\n";
        return 1;
    }

    std::cout << "Noi native core OK | " << regular << " | " << drop
              << " | samples=" << scopes.sample_count
              << " | media-generation=" << closed.generation << '\\n';
    return 0;
}
