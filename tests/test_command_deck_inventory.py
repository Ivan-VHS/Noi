from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "app.py"


def _noi_class() -> ast.ClassDef:
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
    return next(node for node in tree.body
                if isinstance(node, ast.ClassDef) and node.name == "NoiApp")


def test_command_deck_is_the_native_ctrl_k_action_index() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    assert "def open_command_palette(self)" in source
    assert "def _build_command_deck(self)" in source
    assert "self.bind(\"<Control-k>\"" in source or "Control-k" in source
    assert "rank_fuzzy(query" in source
    assert "recent_tools" in source
    assert "COMMAND DECK" in source


def test_every_private_command_deck_callback_resolves_to_a_noi_method() -> None:
    cls = _noi_class()
    methods = {
        node.name for node in cls.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    deck = next(node for node in cls.body
                if isinstance(node, ast.FunctionDef) and node.name == "_build_command_deck")
    private_callbacks = {
        node.attr for node in ast.walk(deck)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "self"
        and node.attr.startswith("_")
    }
    assert private_callbacks
    assert private_callbacks <= methods


def test_command_deck_has_unique_base_action_labels_and_dynamic_families() -> None:
    cls = _noi_class()
    deck = next(node for node in cls.body
                if isinstance(node, ast.FunctionDef) and node.name == "_build_command_deck")
    literal_labels = []
    for node in ast.walk(deck):
        if isinstance(node, ast.Tuple) and len(node.elts) == 2:
            label = node.elts[0]
            if isinstance(label, ast.Constant) and isinstance(label.value, str):
                literal_labels.append(label.value)
    assert len(literal_labels) >= 40
    assert len(literal_labels) == len(set(literal_labels))
    source = SOURCE.read_text(encoding="utf-8")
    for family in ("list_luts", "LENS_PROFILES", "UPSCALE_PROFILES",
                   "DEINTERLACE_PROFILES", "COLOR_MODES", "mods_cache", "shader_vars"):
        assert family in source
