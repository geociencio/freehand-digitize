"""Unit tests for live measurement formatting."""

from __future__ import annotations

import unittest

from freehand_digitize.core.measure import format_area, format_length


class TestMeasureFormatting(unittest.TestCase):
    """Length and area use compact metric units."""

    def test_length_meters(self) -> None:
        self.assertEqual(format_length(12.345), "12.35 m")

    def test_length_kilometers(self) -> None:
        self.assertEqual(format_length(1234.5), "1.23 km")

    def test_area_square_metres(self) -> None:
        self.assertEqual(format_area(50.0), "50.00 m²")

    def test_area_hectares(self) -> None:
        self.assertEqual(format_area(25000.0), "2.50 ha")


if __name__ == "__main__":
    unittest.main()
