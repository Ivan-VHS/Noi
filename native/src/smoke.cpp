#include "noi/studio_core.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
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

    require(RationalRate{25, 1}.valid(), "positive rational frame rate must be valid");
    require(!RationalRate{0, 1}.valid(), "zero numerator must be invalid");
    require(!RationalRate{25, 0}.valid(), "zero denominator must be invalid");
    require(!RationalRate{-25, 1}.valid(), "negative numerator must be invalid");

    const auto regular = format_timecode(1.0, {25, 1});
    const auto drop_2997 = format_timecode(60.06, {30'000, 1'001}, true);
    const auto drop_5994 = format_timecode(60.06, {60'000, 1'001}, true);
    require(regular == "00:00:01:00", "25 fps non-drop timecode must be stable");
    require(drop_2997 == "00:01:00;02", "29.97 fps drop-frame boundary must skip two labels");
    require(drop_5994 == "00:01:00;04", "59.94 fps drop-frame boundary must skip four labels");

    require_invalid_argument(
        [] { (void)format_timecode(-1.0, {25, 1}); },
        "negative time must be rejected");
    require_invalid_argument(
        [] { (void)format_timecode(std::numeric_limits<double>::quiet_NaN(), {25, 1}); },
        "NaN time must be rejected");
    require_invalid_argument(
        [] { (void)format_timecode(1.0, {25, 0}); },
        "invalid frame rate must be rejected");
    require_invalid_argument(
        [] { (void)format_timecode(1.0, {2001, 1}); },
        "unsupported nominal frame rate must be rejected");
}

void test_keyframe_interpolation_and_boundaries()
{
    using namespace noi::native;

    const std::array<Keyframe, 2> linear{{
        {0, 0.0, Interpolation::Linear},
        {10, 10.0, Interpolation::Linear},
    }};
    require(std::abs(evaluate_keyframes(linear, 5) - 5.0) < 1e-9,
            "linear keyframe interpolation must be exact at the midpoint");
    require(evaluate_keyframes(linear, 0) == 0.0 &&
            evaluate_keyframes(linear, 10) == 10.0,
            "keyframes must retain endpoint values");
    require(evaluate_keyframes(linear, 100) == 10.0,
            "frames after the final key must hold the final value");

    const auto evaluate_mode = [](Interpolation mode) {
        const std::array<Keyframe, 2> keys{{
            {0, 0.0, mode},
            {10, 10.0, Interpolation::Linear},
        }};
        return evaluate_keyframes(keys, 5);
    };
    require(std::abs(evaluate_mode(Interpolation::Hold) - 0.0) < 1e-9,
            "hold interpolation must retain the left key value");
    require(std::abs(evaluate_mode(Interpolation::EaseIn) - 2.5) < 1e-9,
            "ease-in interpolation must use a quadratic curve");
    require(std::abs(evaluate_mode(Interpolation::EaseOut) - 7.5) < 1e-9,
            "ease-out interpolation must use the inverse quadratic curve");
    require(std::abs(evaluate_mode(Interpolation::EaseInOut) - 5.0) < 1e-9,
            "ease-in-out interpolation must preserve the midpoint");

    const std::array<Keyframe, 3> unsorted_duplicates{{
        {10, 10.0, Interpolation::Linear},
        {0, 0.0, Interpolation::Linear},
        {10, 20.0, Interpolation::Linear},
    }};
    require(evaluate_keyframes(unsorted_duplicates, 10) == 20.0,
            "the last supplied keyframe must win for duplicate frame numbers");

    const std::array<Keyframe, 1> single{{{4, 12.5, std::nullopt}}};
    require(evaluate_keyframes(single, 100) == 12.5,
            "a single keyframe must remain constant on both sides");

    require_invalid_argument(
        [] { (void)evaluate_keyframes(std::span<const Keyframe>{}, 0); },
        "empty keyframe spans must be rejected");
    require_invalid_argument(
        [&] { (void)evaluate_keyframes(linear, -1); },
        "negative frame indices must be rejected");
    require_invalid_argument(
        [&] { (void)evaluate_keyframes(linear, 10'000'001); },
        "frame indices beyond the documented bound must be rejected");

    const std::array<Keyframe, 2> non_finite{{
        {0, 0.0, Interpolation::Linear},
        {1, std::numeric_limits<double>::infinity(), Interpolation::Linear},
    }};
    require_invalid_argument(
        [&] { (void)evaluate_keyframes(non_finite, 0); },
        "non-finite keyframe values must be rejected");
}

void test_scope_histograms_waveform_and_vectorscope()
{
    using namespace noi::native;

    const std::array<Rgb8, 4> pixels{{
        {255, 0, 0},
        {0, 255, 0},
        {0, 0, 255},
        {255, 255, 255},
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

    std::cout << "Noi C++20 core contract tests passed.\n";
    return 0;
}
