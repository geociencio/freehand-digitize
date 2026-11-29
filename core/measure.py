"""Formatting helpers for live length/area measurements."""

from __future__ import annotations


def format_length(value: float, unit: str = "m") -> str:
    """Return a compact length string."""
    if unit == "m" and value >= 1000:
        return f"{value / 1000:.2f} km"
    return f"{value:.2f} {unit}"


def format_area(value: float, unit: str = "m²") -> str:
    """Return a compact area string."""
    if unit == "m²" and value >= 10000:
        return f"{value / 10000:.2f} ha"
    return f"{value:.2f} {unit}"
