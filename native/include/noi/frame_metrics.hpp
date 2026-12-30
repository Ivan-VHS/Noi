#pragma once

#include "noi/studio_core.hpp"

#include <array>
#include <cstddef>
#include <cstdint>
#include <optional>

namespace noi::native {

inline constexpr std::size_t kFrameMetricsCapacity = 120;
inline constexpr std::uint32_t kQualityUpgradeStableFrames = 120;

enum class QualityTier : std::uint8_t {
    Ultra = 0,
    High,
    Medium,
    Low,
    CpuReference,
};

enum class QualityAction : std::uint8_t {
    Hold = 0,
    Downgrade,
    Upgrade,
    Invalid,
};

struct FrameMetric {
    std::uint64_t frame_id{0};
    double cpu_ms{0.0};
    std::optional<double> gpu_ms{};
    std::optional<double> present_ms{};
};

struct QualityDecision {
    QualityAction action{QualityAction::Hold};
    QualityTier tier{QualityTier::Ultra};
    std::uint32_t stable_frames{0};
};

// Fixed-capacity, single-thread-confined history. record() performs no allocation.
class FrameMetricsProbe final {
public:
    [[nodiscard]] bool record(const FrameMetric& sample) noexcept;
    void clear() noexcept;

    [[nodiscard]] std::size_t sample_count() const noexcept { return count_; }
    [[nodiscard]] std::optional<double> p95_cpu_ms() const noexcept;
    [[nodiscard]] std::optional<double> p95_gpu_ms() const noexcept;
    [[nodiscard]] std::optional<double> p95_present_ms() const noexcept;

private:
    [[nodiscard]] std::optional<double> percentile(bool cpu, bool gpu) const noexcept;

    std::array<FrameMetric, kFrameMetricsCapacity> samples_{};
    std::size_t next_{0};
    std::size_t count_{0};
    std::uint64_t last_frame_id_{0};
    bool has_last_frame_{false};
};

// Consumes measured GPU p95 only. Missing GPU timing never falls back to CPU time.
class AdaptiveQualityPolicy final {
public:
    explicit AdaptiveQualityPolicy(RationalRate target_rate) noexcept;

    [[nodiscard]] QualityDecision evaluate(std::optional<double> p95_gpu_ms) noexcept;
    [[nodiscard]] QualityTier current_tier() const noexcept { return tier_; }
    [[nodiscard]] std::uint32_t stable_frames() const noexcept { return stable_frames_; }
    [[nodiscard]] std::optional<double> frame_budget_ms() const noexcept;

private:
    RationalRate target_rate_{};
    QualityTier tier_{QualityTier::Ultra};
    std::uint32_t stable_frames_{0};
};

} // namespace noi::native
