import json
import subprocess

import pytest

from noi.media_probe import MediaInfo, _ratio, probe_media, recommend_scaler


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



def test_probe_rejects_network_and_ffmpeg_pseudo_protocols(monkeypatch):
    calls = []
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr("noi.media_probe.subprocess.run", lambda *args, **kwargs: calls.append(args) or None)

    for path in (
        "https://example.invalid/video.mp4",
        "ftp://example.invalid/video.mp4",
        "sftp://example.invalid/video.mp4",
        "concat:part1.mp4|part2.mp4",
        "data:application/octet-stream,not-media",
        "//server/share/video.mp4",
        r"\\server\share\video.mp4",
    ):
        assert probe_media(path).video_codec == "—"

    assert calls == []


def test_probe_passes_file_only_protocol_whitelist(monkeypatch, tmp_path):
    captured = {}
    payload = {"format": {"format_name": "mov"}, "streams": []}

    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")

    def fake_run(command, **kwargs):
        captured["command"] = command
        return type("Result", (), {"returncode": 0, "stdout": json.dumps(payload)})()

    monkeypatch.setattr("noi.media_probe.subprocess.run", fake_run)
    probe_media(str(tmp_path / "clip.mov"))

    command = captured["command"]
    assert "-protocol_whitelist" in command
    assert command[command.index("-protocol_whitelist") + 1] == "file"


def test_probe_rejects_unbounded_or_nonfinite_timeouts(monkeypatch):
    calls = []
    monkeypatch.setattr("noi.media_probe.shutil.which", lambda _: "/usr/bin/ffprobe")
    monkeypatch.setattr("noi.media_probe.subprocess.run", lambda *args, **kwargs: calls.append(args))

    for timeout in (0, -1, 30.1, float("inf"), float("nan"), True, "8", 10 ** 10000):
        probe_media("local-video.mp4", timeout=timeout)

    assert calls == []
