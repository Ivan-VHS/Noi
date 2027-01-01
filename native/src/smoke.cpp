#include "noi/media_kernel.hpp"
#include "noi/studio_core.hpp"
#include "noi/frame_metrics.hpp"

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
        std::cerr << "timecode mismatch: " << regular << " / " << drop << '\n';
        return 1;
    }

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
    if (scopes.sample_count != 4 || scopes.vectorscope_density.size() != 64) {
        std::cerr << "scope analysis mismatch\n";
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
