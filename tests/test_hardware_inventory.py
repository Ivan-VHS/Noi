from __future__ import annotations

from unittest.mock import patch

from noi.hardware import collect_hardware_report


def test_hardware_report_discovers_amd_rocm_tools_without_running_them() -> None:
    installed = {
        "ffmpeg": "/usr/bin/ffmpeg",
        "ffprobe": "/usr/bin/ffprobe",
        "ffplay": "/usr/bin/ffplay",
        "nvidia-smi": None,
        "vulkaninfo": "/usr/bin/vulkaninfo",
        "amd-smi": "/opt/rocm/bin/amd-smi",
        "rocminfo": "/opt/rocm/bin/rocminfo",
        "hipcc": "/opt/rocm/bin/hipcc",
    }
    with (
        patch("noi.hardware.shutil.which", side_effect=lambda name: installed.get(name)),
        patch("noi.hardware._bounded_output", return_value="Hardware acceleration:\nvaapi\nvulkan"),
    ):
        report = collect_hardware_report()

    assert report.nvidia_smi is None
    assert report.amd_smi == "/opt/rocm/bin/amd-smi"
    assert report.rocminfo == "/opt/rocm/bin/rocminfo"
    assert report.hipcc == "/opt/rocm/bin/hipcc"
    assert "vulkan" in report.ffmpeg_hwaccels
    assert report.as_dict()["amd_smi"] == "/opt/rocm/bin/amd-smi"


def test_hardware_report_keeps_absent_vendor_tools_unknown() -> None:
    with (
        patch("noi.hardware.shutil.which", return_value=None),
        patch("noi.hardware._bounded_output", return_value=""),
    ):
        report = collect_hardware_report()

    assert report.nvidia_smi is None
    assert report.amd_smi is None
    assert report.rocminfo is None
    assert report.hipcc is None
