"""Stable entry point for the unified Noi desktop application."""

from __future__ import annotations

from collections.abc import Sequence

from .app import main as _run_application


def main(argv: Sequence[str] | None = None) -> int:
    """Start the desktop shell or dispatch one of its read-only utility modes."""
    normalized = None if argv is None else list(argv)
    return int(_run_application(normalized))


if __name__ == "__main__":
    raise SystemExit(main())
