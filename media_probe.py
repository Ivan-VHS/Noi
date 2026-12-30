from __future__ import annotations

import json
import math
import shutil
import subprocess
import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class MediaInfo:
    path: str
    container: str = "—"
    video_codec: str = "—"
    profile: str = "—"
    resolution: str = "—"
    fps: str = "—"
    pixel_format: str = "—"
    bit_depth: str = "—"
    color: str = "—"
    hdr: bool = False
    interlaced: bool = False
    bitrate: str = "—"
    display_aspect: float | None = None


def _ratio(value: str | None) -> float | None:
    if not value or value in {"0/0", "0:0", "N/A"}:
        return None
    try:
        separator = "/" if "/" in value else ":"
        numerator, denominator = value.split(separator, 1)
        return float(numerator) / float(denominator) if float(denominator) else None
    except (ValueError, ZeroDivisionError):
        return None


def _stop_process(process: subprocess.Popen[str]) -> None:
    """Terminate ffprobe and drain its pipes without leaving a child process behind."""
    if process.poll() is None:
        process.terminate()
    try:
        process.communicate(timeout=0.25)
    except subprocess.TimeoutExpired:
        process.kill()
        process.communicate()


def probe_media(
    path: str,
    timeout: float = 8.0,
    *,
    is_cancelled: Callable[[], bool] | None = None,
) -> MediaInfo:
    """Read local stream metadata with ffprobe; never decodes or modifies the file.

    Cancellation is checked while ffprobe runs. A cancelled probe terminates
    its child process so a newer selection does not wait for stale work.
    """
    try:
        timeout_seconds = float(timeout)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("probe timeout must be a finite positive number") from exc
    if not math.isfinite(timeout_seconds) or timeout_seconds <= 0:
        raise ValueError("probe timeout must be a finite positive number")

    executable = shutil.which("ffprobe")
    if not executable or path.startswith(("http://", "https://", "rtsp://", "rtmp://")):
        return MediaInfo(path=path)

    command = [
        executable, "-v", "error", "-show_format", "-show_streams", "-of", "json", path
    ]
    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError:
        return MediaInfo(path=path)

    deadline = time.monotonic() + timeout_seconds
    try:
        while True:
            if is_cancelled is not None and is_cancelled():
                _stop_process(process)
                return MediaInfo(path=path)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                process.kill()
                process.communicate()
                return MediaInfo(path=path)
            try:
                stdout, _stderr = process.communicate(timeout=min(0.1, remaining))
                break
            except subprocess.TimeoutExpired:
                continue
    except OSError:
        if process.poll() is None:
            process.kill()
            process.communicate()
        return MediaInfo(path=path)

    if process.returncode != 0:
        return MediaInfo(path=path)
    try:
        payload: Any = json.loads(stdout)
    except (TypeError, json.JSONDecodeError):
        return MediaInfo(path=path)

    streams = payload.get("streams", []) if isinstance(payload, dict) else []
    video = next((item for item in streams if item.get("codec_type") == "video"), {})
    fmt = payload.get("format", {}) if isinstance(payload, dict) else {}
    if not video:
        return MediaInfo(path=path, container=str(fmt.get("format_name", "—")))
    width, height = video.get("width"), video.get("height")
    pix_fmt = str(video.get("pix_fmt", "—"))
    depth = video.get("bits_per_raw_sample") or video.get("bits_per_sample")
    if not depth:
        depth = 10 if any(token in pix_fmt for token in ("10", "p010", "p210")) else 12 if "12" in pix_fmt else 8
    fps = _ratio(video.get("avg_frame_rate")) or _ratio(video.get("r_frame_rate"))
    display_aspect = _ratio(video.get("display_aspect_ratio"))
    if display_aspect is None and width and height:
        sample_aspect = _ratio(video.get("sample_aspect_ratio")) or 1.0
        display_aspect = (float(width) / float(height)) * sample_aspect
    color_parts = [video.get("color_primaries"), video.get("color_transfer"), video.get("color_space")]
    color = " / ".join(str(item) for item in color_parts if item and item != "unknown") or "Unspecified"
    transfer = str(video.get("color_transfer", "")).lower()
    primaries = str(video.get("color_primaries", "")).lower()
    hdr = transfer in {"smpte2084", "arib-std-b67"} or primaries == "bt2020"
    field_order = str(video.get("field_order", "progressive")).lower()
    bitrate = fmt.get("bit_rate") or video.get("bit_rate")
    return MediaInfo(
        path=path,
        container=str(fmt.get("format_name", "—")),
        video_codec=str(video.get("codec_name", "—")),
        profile=str(video.get("profile", "—")),
        resolution=f"{width} × {height}" if width and height else "—",
        fps=f"{fps:.3f}" if fps else "—",
        pixel_format=pix_fmt,
        bit_depth=f"{depth}-bit" if depth else "—",
        color=color,
        hdr=hdr,
        interlaced=field_order not in {"progressive", "unknown"},
        bitrate=f"{int(bitrate) / 1_000_000:.2f} Mb/s" if str(bitrate).isdigit() else "—",
        display_aspect=display_aspect,
    )


def recommend_scaler(info: MediaInfo) -> str:
    """Small, deterministic policy used by Kalipso-Ult Auto; it is not AI inference."""
    if info.video_codec in {"mjpeg", "mpeg1video", "mpeg2video"} or info.interlaced:
        return "Spline36 Cinema"
    if info.pixel_format not in {"—", "yuv420p", "yuvj420p", "nv12"} and info.bit_depth not in {"8-bit", "—"}:
        return "Smart Edge Adaptive"
    return "Smart Edge Adaptive"
