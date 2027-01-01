"""
Notarius-SI: Tax Compliance & Property Transaction Tax Estimator (Uzbekistan)
Provides preliminary tax calculations for real estate sales and gifts.
"""


def calculate_real_estate_sale_tax(
    purchase_price_uzs: float,
    sale_price_uzs: float,
    held_less_than_36_months: bool = True,
    is_resident: bool = True,
) -> dict:
    """
    Estimate personal income tax (JSHDS / NDFL) on residential real estate sale
    when sold within 36 calendar months of acquisition.
    """
    if not held_less_than_36_months:
        return {
            "taxable_income_uzs": 0,
            "tax_rate_percent": 0.0,
            "estimated_tax_uzs": 0,
            "note": "Exempt from personal income tax (held for 36+ months).",
        }

    profit = max(0.0, sale_price_uzs - purchase_price_uzs)
    rate = 0.12 if is_resident else 0.20
    tax = int(profit * rate)

    return {
        "taxable_income_uzs": int(profit),
        "tax_rate_percent": rate * 100,
        "estimated_tax_uzs": tax,
        "note": "Applies to capital gain on property sold within 36 months.",
    }


def calculate_gift_tax(property_value_uzs: float, is_close_relative: bool = True) -> dict:
    """
    Estimate tax on property received as a gift (Hadya shartnomasi).
    Close relatives are generally exempt under Uzbekistan's Tax Code.
    """
    if is_close_relative:
        return {
            "category": "Close Relative",
            "tax_rate_percent": 0.0,
            "estimated_tax_uzs": 0,
            "note": "Exempt from income tax between close relatives.",
        }

    tax = int(property_value_uzs * 0.12)
    return {
        "category": "Non-Relative",
        "tax_rate_percent": 12.0,
        "estimated_tax_uzs": tax,
        "note": "Standard 12% personal income tax rate for residents.",
    }
