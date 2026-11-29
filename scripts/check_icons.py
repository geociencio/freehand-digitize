#!/usr/bin/env python3
"""Validate the light/dark action icon pairs."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "icons"
STEMS = ("add", "reshape", "difference", "clip", "split", "sampling", "help")
COLORS = {"light": "#2b2b2b", "dark": "#e8e8e8"}


def normalized(text: str, color: str) -> str:
    """Return the SVG with its theme color normalized."""
    return text.replace(color, "<STROKE>")


def main() -> int:
    """Check existence and geometry equality."""
    errors: list[str] = []
    for stem in STEMS:
        texts = {}
        for variant, color in COLORS.items():
            path = ROOT / variant / f"{stem}.svg"
            if not path.is_file() or not path.read_text(encoding="utf-8").strip():
                errors.append(f"missing/empty: {path}")
                continue
            text = path.read_text(encoding="utf-8")
            if color not in text:
                errors.append(f"missing {color}: {path}")
            texts[variant] = normalized(text, color)
        if len(texts) == 2 and texts["light"] != texts["dark"]:
            errors.append(f"geometry differs: {stem}")
    if errors:
        print("❌ Icon check failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"✅ {len(STEMS)} light/dark icon pairs are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
