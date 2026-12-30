import json
import subprocess

import pytest

from noi.media_probe import MediaInfo, probe_media, recommend_scaler


class ImmediateProbe:
    def __init__(self, stdout: str, returncode: int = 0) -> None:
        self.stdout = stdout
        self.returncode = returncode

    def communicate(self, timeout=None):
        return self.stdout, ""

    def poll(self):
        return self.returncode

    def terminate(self):
        self.returncode = -15

    def kill(self):
        self.returncode = -9


class BlockingProbe:
    def __init__(self) -> None:
        self.returncode = None
        self.terminated = False

    def communicate(self, timeout=None):
        if self.terminated:
            return "", ""
        raise subprocess.TimeoutExpired("ffprobe", timeout)

    def poll(self):
        return self.returncode

    def terminate(self):
        self.terminated = True
        self.returncode = -15

    def kill(self):
        self.returncode = -9


class TimedOutProbe:
    def __init__(self) -> None:
        self.returncode = None
        self.killed = False

    def communicate(self, timeout=None):
        if timeout is not None:
            raise subprocess.TimeoutExpired("ffprobe", timeout)
        return "", ""

    def poll(self):
        return self.returncode

    def terminate(self):
        self.returncode = -15

    def kill(self):
        self.killed = True
        self.returncode = -9


def test_probe_reads_codec_color_and_scan_type(monkeypatch, tmp_path):
    payload = {
        "format": {"format_name": "avi", "bit_rate": "12000000"},
        "streams": [{
            "codec_type": "video", "codec_name": "mpeg2video", "profile": "Main",
            "width": 1920, "height": 1080, "pix_fmt": "yuv420p10le",
            "avg_frame_rate": "30000/1001", "field_order": "tt",
            "color_primaries": "bt2020", "color_transfer": "smpte2084", "color_space": "bt2020nc",
        }],
    }
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr(
        "noi.media_probe.subprocess.Popen",
        lambda *args, **kwargs: ImmediateProbe(json.dumps(payload)),
    )
    info = probe_media(str(tmp_path / "sample.avi"))
    assert info.container == "avi"
    assert info.video_codec == "mpeg2video"
    assert info.resolution == "1920 × 1080"
    assert info.interlaced is True
    assert info.display_aspect == 16 / 9
    assert info.hdr is True
    assert info.bit_depth == "10-bit"
    assert recommend_scaler(info) == "Spline36 Cinema"


def test_remote_stream_probe_is_local_only(monkeypatch):
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")

    def unexpected_process(*args, **kwargs):
        raise AssertionError("remote streams must not be passed to ffprobe")

    monkeypatch.setattr("noi.media_probe.subprocess.Popen", unexpected_process)
    assert probe_media("https://example.invalid/stream.m3u8").video_codec == "—"


def test_recommended_scaler_is_deterministic():
    assert recommend_scaler(MediaInfo(path="x", video_codec="h264")) == "Smart Edge Adaptive"


def test_probe_uses_sample_aspect_for_anamorphic_display(monkeypatch, tmp_path):
    payload = {
        "format": {"format_name": "mpegts"},
        "streams": [{
            "codec_type": "video", "codec_name": "mpeg2video", "width": 720, "height": 576,
            "sample_aspect_ratio": "16:15", "display_aspect_ratio": "4:3",
            "avg_frame_rate": "25/1", "field_order": "progressive",
        }],
    }
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr(
        "noi.media_probe.subprocess.Popen",
        lambda *args, **kwargs: ImmediateProbe(json.dumps(payload)),
    )
    info = probe_media(str(tmp_path / "anamorphic.mpg"))
    assert info.display_aspect == 4 / 3


def test_cancelled_probe_terminates_its_child_process(monkeypatch, tmp_path):
    process = BlockingProbe()
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr("noi.media_probe.subprocess.Popen", lambda *args, **kwargs: process)
    info = probe_media(
        str(tmp_path / "cancel.mkv"),
        timeout=10,
        is_cancelled=lambda: True,
    )
    assert info.path.endswith("cancel.mkv")
    assert process.terminated


def test_probe_timeout_kills_a_stuck_ffprobe_process(monkeypatch, tmp_path):
    process = TimedOutProbe()
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr("noi.media_probe.subprocess.Popen", lambda *args, **kwargs: process)
    info = probe_media(str(tmp_path / "stuck.mkv"), timeout=0.001)
    assert info.path.endswith("stuck.mkv")
    assert process.killed


def test_invalid_probe_timeout_is_rejected():
    with pytest.raises(ValueError):
        probe_media("sample.mkv", timeout=float("nan"))
