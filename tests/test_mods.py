from noi.mods import build_mod_filters, list_mods, read_mod


def test_all_bundled_mod_archives_validate_and_are_data_only():
    mods = list_mods()
    assert len(mods) == 33
    assert all(mod.is_builtin for mod in mods)
    assert all(len(mod.pipeline) <= 12 for mod in mods)
    assert all(build_mod_filters(mod) for mod in mods)


def test_mod_filter_mapping_contains_only_supported_operations():
    mod = next(item for item in list_mods() if item.mod_id == "soviet-helios-44-2")
    filters = build_mod_filters(mod)
    assert any("lenscorrection=" in item for item in filters)
    assert any("vignette=" in item for item in filters)


def test_mod_package_rejects_embedded_native_dll(tmp_path):
    import json
    import zipfile
    import pytest

    package = tmp_path / "native-extension.noi-mod"
    manifest = {
        "schema": "noi.mod.v1",
        "id": "native-extension",
        "name": "Native Extension",
        "category": "test",
        "description": "Must remain data-only",
        "version": "1.0.0",
        "pipeline": [],
    }
    with zipfile.ZipFile(package, "w") as archive:
        archive.writestr("manifest.json", json.dumps(manifest))
        archive.writestr("plugin.dll", b"MZ" + bytes(128))

    with pytest.raises(ValueError, match="only a root manifest.json"):
        read_mod(package)
