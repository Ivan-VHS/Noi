from __future__ import annotations

from pathlib import Path

from noi.rpr_contract import load_contract, source_modules, validate_rpr_sources


def test_canonical_pipeline_contract_is_packaged_at_module_root() -> None:
    contract = load_contract()
    assert contract["schema"] == "noi.pipeline-contract.v1"
    assert contract["source_language"] == "Reaper"
    assert contract["kernel_architecture"]["schema"] == "noi.application-kernel.v2"


def test_all_declared_reaper_modules_exist() -> None:
    modules = source_modules()
    assert modules
    assert all(path.is_file() for path in modules)
    assert any(path.name == "noi_kernel.rpr" for path in modules)


def test_reaper_source_inventory_passes_presence_validation() -> None:
    valid, failures = validate_rpr_sources()
    assert valid, failures
