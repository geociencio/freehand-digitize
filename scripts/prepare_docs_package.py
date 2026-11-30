#!/usr/bin/env python3
"""Expose the hyphenated checkout as an importable package for mkdocstrings."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / ".docsite-pkg" / "freehand_digitize"


def main() -> int:
    """Create the temporary package symlink."""
    PACKAGE.parent.mkdir(parents=True, exist_ok=True)
    if PACKAGE.is_symlink() or PACKAGE.exists():
        PACKAGE.unlink()
    PACKAGE.symlink_to(ROOT, target_is_directory=True)
    print(f"✅ Prepared docs package: {PACKAGE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
