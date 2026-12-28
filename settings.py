from __future__ import annotations

import copy
import json
import logging
import math
import os
from pathlib import Path
from typing import Any

APP_DIR_NAME = "Noi"


def config_dir() -> Path:
    """Return the platform-appropriate per-user configuration directory."""
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif os.sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    path = base / APP_DIR_NAME
    path.mkdir(parents=True, exist_ok=True)
    return path


def setup_logging() -> Path:
    log_dir = config_dir() / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / "noi.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[logging.FileHandler(log_path, encoding="utf-8"), logging.StreamHandler()],
        force=True,
    )
    return log_path


class Settings:
    DEFAULTS: dict[str, Any] = {
        "volume": 70,
        "muted": False,
        "speed": 1.0,
        "hwdec": "software",
        "interpolation": False,
        "contrast": 1.0,
        "brightness": 0.0,
        "saturation": 1.0,
        "sharpen": 0.0,
        "denoise": 0.0,
        "deband": False,
        "lut_category": "Majestic",
        "lut_name": "Crown",
        "lut_enabled": False,
        "lens_profile": "Off / Original",
        "upscale_profile": "Kalipso-Ult Auto",
        "deinterlace_profile": "Off / Auto",
        "shader_stack": [],
        "color_mode": "Native / Automatic",
        "focus_assist": "Off",
        "active_mod_id": "",
        "study_profile": "General Frame Review",
        "arrangement_profiles": {},
        "resume_playback": True,
        "last_file": "",
        "last_position": 0.0,
        "window_geometry": "1440x900",
        "ui_config_version": 4,
        "frame_counter_enabled": False,
        "auto_hide_ui": True,
        "reduced_motion": None,
        "high_contrast": None,
        "pixel_shift_enabled": True,
        "recent_tools": [],
        "workspace_presets": {},
        "inspector_pinned": False,
    }

    def __init__(self, path: Path | None = None) -> None:
        self.path = path or (config_dir() / "settings.json")
        self.data = copy.deepcopy(self.DEFAULTS)
        self.load()

    @classmethod
    def _valid_value(cls, key: str, value: Any) -> bool:
        default = cls.DEFAULTS[key]
        if default is None:
            return value is None or type(value) is bool
        if type(default) is bool:
            return type(value) is bool
        if type(default) is int:
            return type(value) is int
        if type(default) is float:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                return False
            try:
                return math.isfinite(float(value))
            except (OverflowError, ValueError):
                return False
        if isinstance(default, str):
            return isinstance(value, str)
        if isinstance(default, list):
            return isinstance(value, list)
        if isinstance(default, dict):
            return isinstance(value, dict)
        return isinstance(value, type(default))

    def load(self) -> None:
        try:
            if self.path.exists():
                loaded = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    for key, value in loaded.items():
                        if key in self.DEFAULTS and self._valid_value(key, value):
                            self.data[key] = copy.deepcopy(value)

                    version = self.data.get("ui_config_version", 1) or 1
                    if type(version) is not int:
                        version = 1
                    if version < 2:
                        self.data.setdefault("auto_hide_ui", True)
                        self.data.setdefault("reduced_motion", None)
                        self.data.setdefault("high_contrast", None)
                        self.data.setdefault("pixel_shift_enabled", True)
                        self.data["ui_config_version"] = 2
                        version = 2
                    if version < 3:
                        self.data.setdefault("recent_tools", [])
                        self.data.setdefault("workspace_presets", {})
                        self.data["ui_config_version"] = 3
                        version = 3
                    if version < 4:
                        self.data.setdefault("frame_counter_enabled", False)
                        self.data["ui_config_version"] = 4
        except (OSError, json.JSONDecodeError, TypeError, ValueError, OverflowError) as exc:
            logging.getLogger(__name__).warning("Could not load settings: %s", exc)

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")
        temporary.replace(self.path)

    def get(self, key: str, default: Any = None) -> Any:
        return self.data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        if key not in self.DEFAULTS:
            raise KeyError(f"Unknown setting: {key}")
        self.data[key] = value
