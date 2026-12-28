import json

from noi.settings import Settings


def test_settings_round_trip_and_unknown_fields_are_ignored(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text(json.dumps({"volume": 88, "future_unknown": "ignored", "arrangement_profiles": {"A": {"contrast": 1.1}}}), encoding="utf-8")
    settings = Settings(path)
    assert settings.get("volume") == 88
    assert settings.get("future_unknown") is None
    settings.set("volume", 42)
    settings.save()
    reloaded = Settings(path)
    assert reloaded.get("volume") == 42
    assert "future_unknown" not in reloaded.data


def test_settings_reject_unknown_keys(tmp_path):
    settings = Settings(tmp_path / "settings.json")
    try:
        settings.set("not_a_setting", True)
    except KeyError:
        pass
    else:
        raise AssertionError("Unknown setting should be rejected")


def test_ui_settings_are_migrated_without_dropping_profiles(tmp_path):
    path = tmp_path / "settings.json"
    original = {"volume": 61, "arrangement_profiles": {"Cinema": {"contrast": 1.2}}}
    path.write_text(json.dumps(original), encoding="utf-8")
    settings = Settings(path)
    assert settings.get("ui_config_version") == 4
    assert settings.get("auto_hide_ui") is True
    assert settings.get("reduced_motion") is None
    assert settings.get("high_contrast") is None
    assert settings.get("recent_tools") == []
    assert settings.get("workspace_presets") == {}
    assert settings.get("volume") == 61
    assert settings.get("arrangement_profiles") == original["arrangement_profiles"]


def test_accessibility_settings_can_be_saved(tmp_path):
    path = tmp_path / "settings.json"
    settings = Settings(path)
    settings.set("reduced_motion", True)
    settings.set("high_contrast", False)
    settings.save()
    loaded = Settings(path)
    assert loaded.get("reduced_motion") is True
    assert loaded.get("high_contrast") is False



def test_malformed_persisted_values_fall_back_to_safe_defaults(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text(
        json.dumps({
            "volume": "loud",
            "speed": float("nan"),
            "recent_tools": "not-a-list",
            "workspace_presets": [],
            "reduced_motion": "sometimes",
            "ui_config_version": "invalid",
        }),
        encoding="utf-8",
    )

    settings = Settings(path)

    assert settings.get("volume") == 70
    assert settings.get("speed") == 1.0
    assert settings.get("recent_tools") == []
    assert settings.get("workspace_presets") == {}
    assert settings.get("reduced_motion") is None
    assert settings.get("ui_config_version") == 4


def test_nested_default_settings_are_not_shared_between_instances(tmp_path):
    first = Settings(tmp_path / "first.json")
    first.get("recent_tools").append("Look")
    first.get("workspace_presets")["Cinema"] = {"contrast": 1.1}

    second = Settings(tmp_path / "second.json")

    assert second.get("recent_tools") == []
    assert second.get("workspace_presets") == {}
