#!/usr/bin/env python3
"""Check Args/Returns coverage for the public Python API."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    *sorted((ROOT / "core").glob("*.py")),
    *sorted((ROOT / "gui").glob("*.py")),
    ROOT / "freehand_plugin.py",
    ROOT / "__init__.py",
]
SKIP = {"self", "cls"}


def is_public(name: str) -> bool:
    """Return whether *name* is part of the public surface."""
    return not name.startswith("_")


def has_section(doc: str, section: str) -> bool:
    """Return whether a Google-style section exists."""
    return any(line.strip().startswith(section) for line in doc.splitlines())


def check_function(path: Path, node: ast.AST, errors: list[str]) -> None:
    """Check one function/method."""
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return
    if not is_public(node.name):
        return
    if any(isinstance(d, ast.Name) and d.id == "property" for d in node.decorator_list):
        return
    args = [a.arg for a in (*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs)]
    args.extend(a.arg for a in (node.args.vararg, node.args.kwarg) if a)
    args = [a for a in args if a not in SKIP]
    doc = ast.get_docstring(node) or ""
    location = f"{path.relative_to(ROOT)}:{node.lineno}"
    if not doc:
        errors.append(f"{location} missing docstring ({node.name})")
        return
    if args and not has_section(doc, "Args:"):
        errors.append(f"{location} missing Args: ({node.name})")
    returns = node.returns
    returns_value = returns is not None and not (
        isinstance(returns, ast.Constant) and returns.value is None
    )
    if returns_value and not has_section(doc, "Returns:"):
        errors.append(f"{location} missing Returns: ({node.name})")


def main() -> int:
    """Run the check."""
    errors: list[str] = []
    for path in FILES:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            check_function(path, node, errors)
    if errors:
        print("❌ Docstring check failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("✅ Public docstrings include Args/Returns where needed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
