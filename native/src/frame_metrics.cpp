#include "noi/frame_metrics.hpp"

#include <algorithm>
#include <cmath>

namespace noi::native {
namespace {

[[nodiscard]] bool valid_duration(const std::optional<double>& value) noexcept {
    return !value.has_value() || (std::isfinite(*value) && *value >= 0.0 && *value <= 1000.0);
}

[[nodiscard]] bool valid_tier_rate(RationalRate rate) noexcept {
    return rate.valid() && std::isfinite(rate.value()) && rate.value() > 0.0 && rate.value() <= 1000.0;
}

[[nodiscard]] std::uint8_t tier_value(QualityTier tier) noexcept {
    return static_cast<std::uint8_t>(tier);
}

} // namespace

bool FrameMetricsProbe::record(const FrameMetric& sample) noexcept {
    if (!std::isfinite(sample.cpu_ms) || sample.cpu_ms < 0.0 || sample.cpu_ms > 1000.0 ||
        !valid_duration(sample.gpu_ms) || !valid_duration(sample.present_ms)) {
        return false;
    }
    if (has_last_frame_ && sample.frame_id <= last_frame_id_) {
        return false;
    }

    samples_[next_] = sample;
    next_ = (next_ + 1U) % samples_.size();
    count_ = std::min(count_ + 1U, samples_.size());
    last_frame_id_ = sample.frame_id;
    has_last_frame_ = true;
    return true;
}

void FrameMetricsProbe::clear() noexcept {
    samples_ = {};
    next_ = 0U;
    count_ = 0U;
    last_frame_id_ = 0U;
    has_last_frame_ = false;
}

std::optional<double> FrameMetricsProbe::percentile(bool cpu, bool gpu) const noexcept {
    std::array<double, kFrameMetricsCapacity> values{};
    std::size_t value_count = 0U;

    for (std::size_t offset = 0U; offset < count_; ++offset) {
        const std::size_t index = (next_ + samples_.size() - count_ + offset) % samples_.size();
        const FrameMetric& sample = samples_[index];
        if (cpu) {
            values[value_count++] = sample.cpu_ms;
        } else if (gpu && sample.gpu_ms.has_value()) {
            values[value_count++] = *sample.gpu_ms;
        } else if (!gpu && !cpu && sample.present_ms.has_value()) {
            values[value_count++] = *sample.present_ms;
        }
    }

    if (value_count == 0U) {
        return std::nullopt;
    }

    std::sort(values.begin(), values.begin() + static_cast<std::ptrdiff_t>(value_count));
    const std::size_t one_based_rank = (value_count * 95U + 99U) / 100U;
    return values[one_based_rank - 1U];
}

std::optional<double> FrameMetricsProbe::p95_cpu_ms() const noexcept {
    return percentile(true, false);
}

std::optional<double> FrameMetricsProbe::p95_gpu_ms() const noexcept {
    return percentile(false, true);
}

std::optional<double> FrameMetricsProbe::p95_present_ms() const noexcept {
    return percentile(false, false);
}

AdaptiveQualityPolicy::AdaptiveQualityPolicy(RationalRate target_rate) noexcept
    : target_rate_(target_rate) {}

std::optional<double> AdaptiveQualityPolicy::frame_budget_ms() const noexcept {
    if (!valid_tier_rate(target_rate_)) {
        return std::nullopt;
    }
    return 1000.0 / target_rate_.value();
}

QualityDecision AdaptiveQualityPolicy::evaluate(std::optional<double> p95_gpu_ms) noexcept {
    const auto budget = frame_budget_ms();
    if (!budget.has_value() ||
        (p95_gpu_ms.has_value() &&
         (!std::isfinite(*p95_gpu_ms) || *p95_gpu_ms < 0.0 || *p95_gpu_ms > 1000.0))) {
        return {QualityAction::Invalid, tier_, stable_frames_};
    }

    if (!p95_gpu_ms.has_value()) {
        stable_frames_ = 0U;
        return {QualityAction::Hold, tier_, stable_frames_};
    }

    if (*p95_gpu_ms > *budget * 0.95) {
        stable_frames_ = 0U;
        const auto current = tier_value(tier_);
        if (current < tier_value(QualityTier::CpuReference)) {
            tier_ = static_cast<QualityTier>(current + 1U);
            return {QualityAction::Downgrade, tier_, stable_frames_};
        }
        return {QualityAction::Hold, tier_, stable_frames_};
    }

    if (*p95_gpu_ms <= *budget * 0.80) {
        if (stable_frames_ < kQualityUpgradeStableFrames) {
            ++stable_frames_;
        }
        if (stable_frames_ >= kQualityUpgradeStableFrames && tier_ != QualityTier::Ultra) {
            const auto current = tier_value(tier_);
            tier_ = static_cast<QualityTier>(current - 1U);
            stable_frames_ = 0U;
            return {QualityAction::Upgrade, tier_, stable_frames_};
        }
        return {QualityAction::Hold, tier_, stable_frames_};
    }

    // The hysteresis band prevents a near-budget sample from counting as stable headroom.
    stable_frames_ = 0U;
    return {QualityAction::Hold, tier_, stable_frames_};
}

} // namespace noi::native
