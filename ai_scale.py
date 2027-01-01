from __future__ import annotations

import json
import os
import shutil
import subprocess
from dataclasses import dataclass
import math

from PIL import Image
from typing import Any

PROTOCOL = "noi.ai-scale.v1"


@dataclass(frozen=True)
class AiScaleBackend:
    available: bool
    executable: str | None = None
    provider: str = ""
    version: str = ""
    real_time: bool = False
    message: str = "No compatible local AI Video Scale backend is installed."


def discover_backend() -> AiScaleBackend:
    """Discover only a backend that explicitly advertises Noi's real-time protocol."""
    explicit = os.environ.get("NOI_AI_SCALE_BACKEND", "").strip()
    executable = explicit or shutil.which("noi-ai-scale")
    if not executable:
        return AiScaleBackend(False)
    try:
        result = subprocess.run(
            [executable, "--noi-capabilities"],
            capture_output=True,
            text=True,
            timeout=2.5,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return AiScaleBackend(False, executable=executable, message=f"Backend probe failed: {exc}")
    if result.returncode != 0:
        return AiScaleBackend(False, executable=executable, message="Backend did not return a successful capability probe.")
    try:
        payload: Any = json.loads(result.stdout)
    except json.JSONDecodeError:
        return AiScaleBackend(False, executable=executable, message="Backend returned invalid JSON capabilities.")
    if not isinstance(payload, dict) or payload.get("protocol") != PROTOCOL:
        return AiScaleBackend(False, executable=executable, message=f"Backend does not implement {PROTOCOL}.")
    realtime = bool(payload.get("real_time_video_frames"))
    if not realtime:
        return AiScaleBackend(False, executable=executable, message="Backend is present but does not advertise real-time frame processing.")
    return AiScaleBackend(
        True,
        executable=executable,
        provider=str(payload.get("provider", "External model backend")),
        version=str(payload.get("version", "unknown")),
        real_time=True,
        message="Compatible local AI Video Scale backend found.",
    )

def upscale_frame(frame: Image.Image, *, scale: float = 2.0,
                  filter_name: str = "lanczos") -> Image.Image:
    """Return a high-quality CPU-upscaled still/video frame without mutating it.

    This is a deterministic resampling fallback, not AI reconstruction. The
    real-time AI path remains discover_backend() and its noi.ai-scale.v1 ABI.
    """
    if not isinstance(frame, Image.Image):
        raise TypeError("frame must be a Pillow Image")
    if not math.isfinite(scale) or not (1.0 < scale <= 4.0):
        raise ValueError("scale must be finite and greater than 1.0, up to 4.0")
    resamplers = {
        "nearest": Image.Resampling.NEAREST,
        "bilinear": Image.Resampling.BILINEAR,
        "bicubic": Image.Resampling.BICUBIC,
        "lanczos": Image.Resampling.LANCZOS,
    }
    if filter_name not in resamplers:
        raise ValueError(f"unsupported upscaling filter: {filter_name}")
    width, height = frame.size
    new_size = (max(width + 1, int(math.floor(width * scale + 0.5))),
                max(height + 1, int(math.floor(height * scale + 0.5))))
    if new_size[0] > 16384 or new_size[1] > 16384 or new_size[0] * new_size[1] > 100_000_000:
        raise ValueError("upscaled frame exceeds the configured resource budget")
    return frame.resize(new_size, resample=resamplers[filter_name])

