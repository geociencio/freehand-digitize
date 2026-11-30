"""Formatting helpers for live length/area measurements."""

from __future__ import annotations


def format_length(value: float, unit: str = "m") -> str:
    """Return a compact length string.

    Args:
        value: Length expressed in *unit*.
        unit: Unit suffix. Metres are converted to kilometres from 1000 upwards;
            other units are shown unchanged.

    Returns:
        The value with two decimals and the effective unit suffix.
    """
    if unit == "m" and value >= 1000:
        return f"{value / 1000:.2f} km"
    return f"{value:.2f} {unit}"


def format_area(value: float, unit: str = "m²") -> str:
    """Return a compact area string.

    Args:
        value: Area expressed in *unit*.
        unit: Unit suffix. Square metres are converted to hectares from 10000
            upwards; other units are shown unchanged.

    Returns:
        The value with two decimals and the effective unit suffix.
    """
    if unit == "m²" and value >= 10000:
        return f"{value / 10000:.2f} ha"
    return f"{value:.2f} {unit}"
