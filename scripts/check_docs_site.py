#!/usr/bin/env python3
"""Validate the bilingual MkDocs source before building."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docsite"
LANGS = ("en", "es")
FENCE = re.compile(r"^```", re.MULTILINE)


def pages(lang: str) -> dict[str, Path]:
    """Return relative page paths for a locale."""
    return {path.relative_to(DOCS / lang).as_posix(): path for path in (DOCS / lang).rglob("*.md")}


def main() -> int:
    """Check page parity, placeholders and code fences."""
    errors: list[str] = []
    en, es = pages("en"), pages("es")
    for rel in sorted(set(en) | set(es)):
        if rel not in en:
            errors.append(f"missing en page: {rel}")
        if rel not in es:
            errors.append(f"missing es page: {rel}")
    for lang, files in (("en", en), ("es", es)):
        for rel, path in files.items():
            text = path.read_text(encoding="utf-8")
            if "{{" in text or "TODO" in text:
                errors.append(f"placeholder in {lang}/{rel}")
            if len(FENCE.findall(text)) % 2:
                errors.append(f"unbalanced code fence in {lang}/{rel}")
    if errors:
        print("❌ Documentation site check failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"✅ {len(en)} bilingual pages (EN/ES) are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
