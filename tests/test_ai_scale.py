import json
from types import SimpleNamespace

from PIL import Image
import pytest

from noi.ai_scale import PROTOCOL, discover_backend, upscale_frame


def test_ai_backend_is_not_claimed_without_an_installed_adapter(monkeypatch):
    monkeypatch.delenv("NOI_AI_SCALE_BACKEND", raising=False)
    monkeypatch.setattr("noi.ai_scale.shutil.which", lambda _: None)
    assert discover_backend().available is False


def test_ai_backend_must_advertise_exact_runtime_protocol(monkeypatch):
    monkeypatch.setenv("NOI_AI_SCALE_BACKEND", "/tmp/noi-ai-scale")
    monkeypatch.setattr("noi.ai_scale.subprocess.run", lambda *a, **k: SimpleNamespace(returncode=0, stdout=json.dumps({"protocol": PROTOCOL, "provider": "Test", "version": "0.1", "real_time_video_frames": True})))
    backend = discover_backend()
    assert backend.available is True
    assert backend.provider == "Test"


def test_non_realtime_backend_is_rejected(monkeypatch):
    monkeypatch.setenv("NOI_AI_SCALE_BACKEND", "/tmp/noi-ai-scale")
    monkeypatch.setattr("noi.ai_scale.subprocess.run", lambda *a, **k: SimpleNamespace(returncode=0, stdout=json.dumps({"protocol": PROTOCOL, "real_time_video_frames": False})))
    assert discover_backend().available is False

def test_cpu_frame_upscale_preserves_mode_and_source_pixels():
    frame = Image.new("RGBA", (2, 3), (20, 40, 60, 128))
    result = upscale_frame(frame, scale=2, filter_name="lanczos")
    assert result.size == (4, 6)
    assert result.mode == "RGBA"
    assert frame.size == (2, 3)
    assert frame.getpixel((0, 0)) == (20, 40, 60, 128)


def test_cpu_frame_upscale_supports_pixel_art_filter():
    frame = Image.new("RGB", (2, 2))
    frame.putdata([(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255)])
    result = upscale_frame(frame, scale=2, filter_name="nearest")
    assert result.size == (4, 4)
    assert result.getpixel((0, 0)) == (255, 0, 0)
    assert result.getpixel((3, 3)) == (255, 255, 255)


@pytest.mark.parametrize("scale", [0.5, 1.0, 4.01, float("nan"), float("inf")])
def test_cpu_frame_upscale_rejects_invalid_scale(scale):
    with pytest.raises(ValueError):
        upscale_frame(Image.new("RGB", (2, 2)), scale=scale)


def test_cpu_frame_upscale_rejects_unknown_filter():
    with pytest.raises(ValueError):
        upscale_frame(Image.new("RGB", (2, 2)), filter_name="ai-magic")

