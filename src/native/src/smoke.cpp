#include "noi/media_kernel.hpp"
#include "noi/studio_core.hpp"
#include "noi/frame_metrics.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>

namespace {

void require(bool condition, const char* message)
{
    if (!condition) {
        throw std::runtime_error(message);
    }
}

template <typename Function>
void require_invalid_argument(Function&& operation, const char* message)
{
    bool rejected = false;
    try {
        operation();
    } catch (const std::invalid_argument&) {
        rejected = true;
    }
    require(rejected, message);
}

std::uint64_t sum(const std::vector<std::uint64_t>& values)
{
    return std::accumulate(values.begin(), values.end(), std::uint64_t{0});
}

void test_rational_rates_and_timecode()
{
    using namespace noi::native;

    const auto regular = format_timecode(1.0, {25, 1});
    const auto drop_2997 = format_timecode(60.06, {30'000, 1'001}, true);
    const auto drop_5994 = format_timecode(60.06, {60'000, 1'001}, true);
    require(regular == "00:00:01:00", "25 fps non-drop timecode must be stable");
    require(drop_2997 == "00:01:00;02", "29.97 fps drop-frame boundary must skip two labels");
    require(drop_5994 == "00:01:00;04", "59.94 fps drop-frame boundary must skip four labels");

    const std::array<Keyframe, 2> keys{{
        {0, 0.0, Interpolation::Linear},
        {10, 10.0, Interpolation::Linear}
    }};
    if (std::abs(evaluate_keyframes(keys, 5) - 5.0) > 1e-9) {
        std::cerr << "keyframe interpolation mismatch\n";
        return 1;
    }

    const std::array<Rgb8, 4> pixels{{
        {255, 0, 0}, {0, 255, 0}, {0, 0, 255}, {255, 255, 255}
    }};
    const auto scopes = analyze_rgb_samples(pixels, 16, 8, 8);

    require(scopes.sample_count == pixels.size(), "scope sample count must match input");
    require(scopes.red_histogram.size() == 16 &&
            scopes.green_histogram.size() == 16 &&
            scopes.blue_histogram.size() == 16 &&
            scopes.luma_histogram.size() == 16,
            "all histograms must use the requested bin count");
    require(sum(scopes.red_histogram) == pixels.size() &&
            sum(scopes.green_histogram) == pixels.size() &&
            sum(scopes.blue_histogram) == pixels.size() &&
            sum(scopes.luma_histogram) == pixels.size(),
            "each histogram must account for every input sample");
    require(scopes.waveform_min.size() == 8 &&
            scopes.waveform_max.size() == 8 &&
            sum(scopes.waveform_samples) == pixels.size(),
            "waveform columns must account for every sample");
    require(scopes.vectorscope_size == 8 &&
            scopes.vectorscope_density.size() == 64 &&
            sum(scopes.vectorscope_density) == pixels.size(),
            "vectorscope density must account for every sample");

    for (std::size_t column = 0; column < scopes.waveform_min.size(); ++column) {
        require(scopes.waveform_min[column] >= 0.0 &&
                scopes.waveform_max[column] <= 1.0 &&
                scopes.waveform_min[column] <= scopes.waveform_max[column],
                "waveform extrema must stay in normalized RGB/luma bounds");
    }

    require_invalid_argument(
        [] { (void)analyze_rgb_samples(std::span<const Rgb8>{}, 16, 8, 8); },
        "empty scope input must be rejected");
    require_invalid_argument(
        [&] { (void)analyze_rgb_samples(pixels, 7, 8, 8); },
        "scope histogram dimensions below the supported minimum must be rejected");
    require_invalid_argument(
        [&] { (void)analyze_rgb_samples(pixels, 16, 513, 8); },
        "waveform dimensions above the supported maximum must be rejected");
    require_invalid_argument(
        [&] { (void)analyze_rgb_samples(pixels, 16, 8, 7); },
        "vectorscope dimensions below the supported minimum must be rejected");
}

} // namespace

int main()
{
    try {
        test_rational_rates_and_timecode();
        test_keyframe_interpolation_and_boundaries();
        test_scope_histograms_waveform_and_vectorscope();
    } catch (const std::exception& error) {
        std::cerr << "[FAIL] " << error.what() << '\n';
        return 1;
    }
    FrameMetricsProbe frame_metrics;
    for (std::uint64_t frame = 1; frame <= 120; ++frame) {
        const double gpu_ms = frame == 120 ? 20.0 : 10.0;
        if (!frame_metrics.record({frame, 3.0 + static_cast<double>(frame) / 100.0,
                                   gpu_ms, std::nullopt})) {
            std::cerr << "frame telemetry rejected a valid sample\n";
            return 1;
        }
    }
    if (frame_metrics.sample_count() != 120 ||
        !frame_metrics.p95_gpu_ms().has_value() ||
        std::abs(*frame_metrics.p95_gpu_ms() - 10.0) > 1e-9 ||
        frame_metrics.p95_present_ms().has_value()) {
        std::cerr << "frame telemetry percentile mismatch\n";
        return 1;
    }
    if (frame_metrics.record({120, 3.0, 10.0, std::nullopt}) ||
        frame_metrics.record({121, -1.0, 10.0, std::nullopt})) {
        std::cerr << "frame telemetry accepted a duplicate or invalid sample\n";
        return 1;
    }

    AdaptiveQualityPolicy quality_policy({60, 1});
    if (quality_policy.evaluate(std::nullopt).tier != QualityTier::Ultra) {
        std::cerr << "missing GPU timing changed quality\n";
        return 1;
    }
    const auto downgrade = quality_policy.evaluate(18.0);
    if (downgrade.action != QualityAction::Downgrade ||
        downgrade.tier != QualityTier::High) {
        std::cerr << "over-budget GPU timing did not lower quality\n";
        return 1;
    }
    for (std::uint32_t frame = 0; frame < 40U; ++frame) {
        (void)quality_policy.evaluate(12.0);
    }
    if (quality_policy.stable_frames() != 40U) {
        std::cerr << "stable GPU headroom counter mismatch\n";
        return 1;
    }
    if (quality_policy.evaluate(std::nullopt).stable_frames != 0U) {
        std::cerr << "missing GPU timing did not reset the stable-headroom streak\n";
        return 1;
    }

    QualityDecision quality_decision{};
    for (std::uint32_t frame = 0; frame < kQualityUpgradeStableFrames; ++frame) {
        quality_decision = quality_policy.evaluate(12.0);
    }
    if (quality_decision.action != QualityAction::Upgrade ||
        quality_decision.tier != QualityTier::Ultra) {
        std::cerr << "stable GPU headroom did not restore one quality tier\n";
        return 1;
    }

    std::cout << "Noi C++20 core OK | " << regular << " | " << drop
              << " | samples=" << scopes.sample_count << '\n';
    return 0;
}
