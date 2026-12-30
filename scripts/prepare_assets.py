#!/usr/bin/env python3
"""Copy authored runtime resources into the package's assets directory."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ROOT_ASSETS = (
    "color-covenant-2026.v1.json",
    "feature_catalog.v1.json",
    "interaction-pact-2026.v1.json",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "noi-cinema-atmosphere.png",
    "noi-cinema-placeholder.png",
    "noi_pipeline_contract.v1.json",
    "studio_fabric_contract.v1.json",
    "ui_contract.v1.json",
    "ui_tokens.json",
)

FOCUS_SHADERS = (
    "noi_focus_peaking.glsl",
    "noi_focus_peaking_soft.glsl",
    "noi_focus_peaking_strong.glsl",
)


def prepare_assets(root: Path = ROOT) -> dict[str, int]:
    root = Path(root).resolve()
    asset_root = root / "assets"
    asset_root.mkdir(parents=True, exist_ok=True)

    copied_root_files = 0
    for filename in ROOT_ASSETS:
        source = root / filename
        if not source.is_file():
            raise FileNotFoundError(f"Required Noi runtime resource is missing: {source}")
        shutil.copy2(source, asset_root / filename)
        copied_root_files += 1

    source_shaders = root / "shaders"
    shader_root = asset_root / "shaders"
    shader_root.mkdir(parents=True, exist_ok=True)
    for filename in FOCUS_SHADERS:
        source = source_shaders / filename
        if not source.is_file():
            raise FileNotFoundError(f"Required focus shader is missing: {source}")
        shutil.copy2(source, shader_root / filename)

    source_reaper = root / "reaper"
    reaper_root = asset_root / "reaper"
    reaper_root.mkdir(parents=True, exist_ok=True)
    reaper_files = sorted(source_reaper.glob("*.rpr"))
    if not reaper_files:
        raise FileNotFoundError(f"No Reaper modules found in {source_reaper}")
    for source in reaper_files:
        shutil.copy2(source, reaper_root / source.name)

    mod_root = asset_root / "mods"
    mod_count = len(list(mod_root.glob("*.noi-mod"))) if mod_root.is_dir() else 0
    if root == ROOT.resolve() and mod_count != 33:
        raise FileNotFoundError(f"Expected 33 generated .noi-mod packages in {mod_root}, found {mod_count}")

    package_asset_root = root / "src" / "noi" / "assets"
    package_asset_root.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(asset_root, package_asset_root, dirs_exist_ok=True)

    return {
        "root_resources": copied_root_files,
        "focus_shaders": len(FOCUS_SHADERS),
        "reaper_assets": len(reaper_files),
    }


def main() -> int:
    result = prepare_assets()
    print(
        "Prepared Noi runtime assets: "
        f"{result['root_resources']} root resources, "
        f"{result['focus_shaders']} focus shaders, "
        f"{result['reaper_assets']} Reaper modules."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
