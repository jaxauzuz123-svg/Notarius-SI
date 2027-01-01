"""
Unit tests for Notarius-SI fee and tax calculation modules.
Run with: python -m unittest test_calculator.py
"""

import unittest
from calculator import calculate_poa_fee, calculate_real_estate_fee
from tax_calculator import calculate_real_estate_sale_tax, calculate_gift_tax


class TestNotariusCalculators(unittest.TestCase):
    def test_poa_close_relative(self):
        result = calculate_poa_fee(is_close_relative=True, bhm=375_000)
        self.assertEqual(result["estimated_duty_uzs"], 187_500)

    def test_poa_other_person(self):
        result = calculate_poa_fee(is_close_relative=False, bhm=375_000)
        self.assertEqual(result["estimated_duty_uzs"], 1_125_000)

    def test_real_estate_fee_under_100_sqm(self):
        result = calculate_real_estate_fee(area_sqm=80, is_tashkent_or_regional_center=True, bhm=375_000)
        self.assertEqual(result["estimated_duty_uzs"], 375_000)

    def test_sale_tax_exempt_after_36_months(self):
        result = calculate_real_estate_sale_tax(
            purchase_price_uzs=400_000_000,
            sale_price_uzs=550_000_000,
            held_less_than_36_months=False,
        )
        self.assertEqual(result["estimated_tax_uzs"], 0)

    def test_gift_tax_close_relative(self):
        result = calculate_gift_tax(property_value_uzs=500_000_000, is_close_relative=True)
        self.assertEqual(result["estimated_tax_uzs"], 0)


if __name__ == "__main__":
    unittest.main()
