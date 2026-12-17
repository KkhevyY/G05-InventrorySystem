"""Unit tests for logic.py. Run from the project folder with:
python -m unittest discover -s tests
"""

import os
import sys
import unittest

# Let the tests find logic.py in the parent folder.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import logic


class TestLogic(unittest.TestCase):
    """Tests for validation, discounts and stock status."""

    def test_validate_int_valid(self):
        """A normal whole number is accepted."""
        self.assertEqual(logic.validate_int("5"), 5)

    def test_validate_int_invalid(self):
        """Letters and too-small numbers are rejected."""
        self.assertIsNone(logic.validate_int("abc"))
        self.assertIsNone(logic.validate_int("-1"))

    def test_discount_tiers(self):
        """Discount is 0%, 5% and 10% at 1, 10 and 20 units."""
        self.assertEqual(logic.calculate_total(10, 5), 50.0)
        self.assertEqual(logic.calculate_total(10, 10), 95.0)
        self.assertEqual(logic.calculate_total(10, 20), 180.0)

    def test_stock_status(self):
        """Status label matches the stock level."""
        self.assertEqual(logic.stock_status(0, 5), "OUT OF STOCK")
        self.assertEqual(logic.stock_status(3, 5), "LOW - restock")
        self.assertEqual(logic.stock_status(20, 5), "OK")


if __name__ == "__main__":
    unittest.main()
