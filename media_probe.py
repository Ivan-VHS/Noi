from __future__ import annotations

import json
import math
import re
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


def _ratio(value: Any) -> float | None:
    """Parse a positive finite aspect/frame-rate ratio from ffprobe metadata."""
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text in {"0/0", "0:0", "N/A"}:
        return None
    try:
        separator = "/" if "/" in text else ":"
        numerator_text, denominator_text = text.split(separator, 1)
        numerator = float(numerator_text)
        denominator = float(denominator_text)
        if not math.isfinite(numerator) or not math.isfinite(denominator):
            return None
        if numerator <= 0.0 or denominator <= 0.0:
            return None
        ratio = numerator / denominator
        return ratio if math.isfinite(ratio) and ratio > 0.0 else None
    except (ValueError, ZeroDivisionError, OverflowError):
        return None


def _is_local_media_path(path: str) -> bool:
    """Accept filesystem paths only; never let ffprobe open network or pseudo-protocols."""
    if not isinstance(path, str) or not path or path != path.strip():
        return False
    if path.startswith(("//", "\\\\")):
        return False
    has_uri_scheme = re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", path) is not None
    is_windows_drive = re.match(r"^[A-Za-z]:[\\/]", path) is not None
    return not (has_uri_scheme and not is_windows_drive)


def probe_media(path: str, timeout: float = 8.0) -> MediaInfo:
    """Read local stream metadata with ffprobe. Never decodes or modifies the file."""
    if not _is_local_media_path(path):
        return MediaInfo(path=path if isinstance(path, str) else "")
    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool):
        return MediaInfo(path=path)
    try:
        bounded_timeout = float(timeout)
    except (OverflowError, ValueError):
        return MediaInfo(path=path)
    if not math.isfinite(bounded_timeout) or not 0.1 <= bounded_timeout <= 30.0:
        return MediaInfo(path=path)
    executable = shutil.which("ffprobe")
    if not executable:
        return MediaInfo(path=path)

    command = [
        executable, "-v", "error", "-protocol_whitelist", "file",
        "-show_format", "-show_streams", "-of", "json", path
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=bounded_timeout, check=False)
        if result.returncode != 0:
            return MediaInfo(path=path)
        payload: Any = json.loads(result.stdout or "{}")
    except (OSError, subprocess.SubprocessError, TypeError, ValueError, json.JSONDecodeError):
        return MediaInfo(path=path)

    if not isinstance(payload, dict):
        return MediaInfo(path=path)
    raw_format = payload.get("format")
    fmt = raw_format if isinstance(raw_format, dict) else {}
    raw_streams = payload.get("streams")
    streams = [stream for stream in raw_streams if isinstance(stream, dict)] if isinstance(raw_streams, list) else []
    video = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
    container = _metadata_text(fmt.get("format_name"))
    if video is None:
        return MediaInfo(path=path, container=container)

    width = _positive_int(video.get("width"))
    height = _positive_int(video.get("height"))
    pix_fmt = _metadata_text(video.get("pix_fmt"))
    depth = _positive_int(video.get("bits_per_raw_sample")) or _positive_int(video.get("bits_per_sample"))
    if depth is None:
        depth = 10 if any(token in pix_fmt for token in ("10", "p010", "p210")) else 12 if "12" in pix_fmt else 8

    fps = _ratio(video.get("avg_frame_rate")) or _ratio(video.get("r_frame_rate"))
    display_aspect = _ratio(video.get("display_aspect_ratio"))
    if display_aspect is None and width is not None and height is not None:
        sample_aspect = _ratio(video.get("sample_aspect_ratio")) or 1.0
        display_aspect = (float(width) / float(height)) * sample_aspect

    color_parts = [
        value for value in (
            video.get("color_primaries"),
            video.get("color_transfer"),
            video.get("color_space"),
        )
        if isinstance(value, str) and value and value.lower() not in {"unknown", "unspecified"}
    ]
    color = " / ".join(color_parts) or "Unspecified"
    transfer = _metadata_text(video.get("color_transfer")).lower()
    primaries = _metadata_text(video.get("color_primaries")).lower()
    hdr = transfer in {"smpte2084", "arib-std-b67"} or primaries == "bt2020"
    field_order = _metadata_text(video.get("field_order")).lower()
    interlaced = field_order in {"tt", "bb", "tb", "bt"}
    bitrate = _positive_int(fmt.get("bit_rate")) or _positive_int(video.get("bit_rate"))

    return MediaInfo(
        path=path,
        container=container,
        video_codec=_metadata_text(video.get("codec_name")),
        profile=_metadata_text(video.get("profile")),
        resolution=f"{width} × {height}" if width is not None and height is not None else "—",
        fps=f"{fps:.3f}" if fps is not None else "—",
        pixel_format=pix_fmt,
        bit_depth=f"{depth}-bit",
        color=color,
        hdr=hdr,
        interlaced=interlaced,
        bitrate=f"{bitrate / 1_000_000:.2f} Mb/s" if bitrate is not None else "—",
        display_aspect=display_aspect,
    )


def recommend_scaler(info: MediaInfo) -> str:
    """Small, deterministic policy used by Kalipso-Ult Auto; it is not AI inference."""
    if info.video_codec in {"mjpeg", "mpeg1video", "mpeg2video"} or info.interlaced:
        return "Spline36 Cinema"
    if info.pixel_format not in {"—", "yuv420p", "yuvj420p", "nv12"} and info.bit_depth not in {"8-bit", "—"}:
        return "Smart Edge Adaptive"
    return "Smart Edge Adaptive"
