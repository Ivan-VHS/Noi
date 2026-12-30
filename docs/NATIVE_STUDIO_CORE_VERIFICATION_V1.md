# Noi native studio core — verification contract v1

**Library:** `noi_cinecore`  
**Public API:** `native/include/noi/studio_core.hpp`  
**Implementation:** `native/src/studio_core.cpp`  
**CTest:** `noi_native_core_smoke`  
**Status:** native C++20 helper implementation and expanded contract tests.

## Purpose

The native studio core provides bounded, host-independent utilities for rational frame rates, timecode formatting, keyframe evaluation and RGB scope aggregation. These functions do not decode media, render frames, drive a GPU or replace the FFplay/FFmpeg playback host.

## Timecode

`RationalRate` is valid only when numerator and denominator are positive. `format_timecode` accepts finite, non-negative seconds and a supported nominal frame rate from 1 through 1000.

| Rate | Mode | Example at 60.06 seconds |
|---|---|---|
| 25/1 | Non-drop | `00:00:01:00` at 1 second |
| 30000/1001 | Drop-frame | `00:01:00;02` |
| 60000/1001 | Drop-frame | `00:01:00;04` |

Drop-frame formatting changes the timecode labels; it does not remove decoded video frames. Unsupported drop-frame rates remain non-drop formatted. Invalid rates, negative/NaN/infinite time inputs and unsupported nominal rates throw `std::invalid_argument`.

## Keyframe evaluation

- Input frames must be between 0 and 10,000,000 inclusive.
- At least one keyframe is required. Each keyframe must have an in-range non-negative frame and a finite value.
- Input keyframes are stable-sorted by frame. When multiple keys share a frame, the last key supplied by the caller wins.
- Values before the first key and after the last key hold the nearest endpoint.
- Interpolation is selected from the left key (or the caller's fallback): Hold, Linear, EaseIn, EaseOut or EaseInOut.

## RGB scopes

`analyze_rgb_samples` accepts 1 through 2,000,000 RGB8 samples.

| Output | Contract |
|---|---|
| RGB and luma histograms | 8–256 bins; every sample contributes exactly once to each channel histogram. |
| Waveform | 8–512 columns; reports normalized min/max and sample count per column. |
| Vectorscope | 8–128 grid size; density grid contains one count per input sample. |

The luma weighting is Rec.709-style normalized RGB weighting (0.2126 R + 0.7152 G + 0.0722 B). The API returns numeric summaries; it does not create a UI scope widget or claim calibrated broadcast measurement.

## Verification

The `noi_native_core_smoke` CTest now covers:

- positive/invalid rational rates and exact 25, 29.97 and 59.94 timecode cases;
- rejection of negative, non-finite and unsupported time inputs;
- all five keyframe interpolation modes, unsorted and duplicate frames, endpoint hold and malformed inputs;
- histogram sample conservation, waveform sample conservation, vectorscope density conservation and dimension/input bounds.

Run from the native core directory:

```sh
cmake -S native -B build/native
cmake --build build/native --parallel
ctest --test-dir build/native --output-on-failure
```

## Boundary

These helpers are bounded data-processing primitives. They are not a codec, playback engine, color-management pipeline, optical calibration service or full motion-graphics renderer.
