from pathlib import Path
import json
import zipfile

from scripts.prepare_assets import FOCUS_SHADERS, ROOT_ASSETS, prepare_assets


def test_prepare_assets_copies_runtime_contracts_and_media(tmp_path):
    for filename in ROOT_ASSETS:
        source = tmp_path / filename
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_bytes(filename.encode("utf-8"))

    for filename in FOCUS_SHADERS:
        source = tmp_path / "shaders" / filename
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("// focus shader source\n", encoding="utf-8")

    reaper_source = tmp_path / "reaper" / "noi_visual_interaction.rpr"
    reaper_source.parent.mkdir(parents=True, exist_ok=True)
    reaper_source.write_text("export craft\nyield\n", encoding="utf-8")

    generated_mods = tmp_path / "assets" / "mods"
    generated_mods.mkdir(parents=True, exist_ok=True)
    for index in range(33):
        path = generated_mods / f"fixture-{index:02d}.noi-mod"
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(
                "manifest.json",
                json.dumps({
                    "schema": "noi.mod.v1",
                    "id": f"fixture-{index:02d}",
                    "name": f"Fixture {index:02d}",
                    "version": "1.0.0",
                    "pipeline": [{"type": "eq", "contrast": 1.0}],
                }),
            )

    result = prepare_assets(tmp_path)

    assert result == {"root_resources": len(ROOT_ASSETS), "focus_shaders": 3, "reaper_assets": 1}
    for filename in ROOT_ASSETS:
        assert (tmp_path / "assets" / filename).read_bytes() == filename.encode("utf-8")
    for filename in FOCUS_SHADERS:
        assert (tmp_path / "assets" / "shaders" / filename).is_file()
    assert (tmp_path / "assets" / "reaper" / "noi_visual_interaction.rpr").is_file()

    package_assets = tmp_path / "src" / "noi" / "assets"
    for filename in ROOT_ASSETS:
        assert (package_assets / filename).read_bytes() == filename.encode("utf-8")
    for filename in FOCUS_SHADERS:
        assert (package_assets / "shaders" / filename).is_file()
    assert (package_assets / "reaper" / "noi_visual_interaction.rpr").is_file()
    assert len(list((package_assets / "mods").glob("*.noi-mod"))) == 33
