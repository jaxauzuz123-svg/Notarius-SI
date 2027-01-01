"""
Notarius-SI: Notarial State Duty & Fee Calculator (Uzbekistan)
Calculates estimated state duties based on Base Calculation Value (BHM).
"""

DEFAULT_BHM = 375_000  # Base Calculation Value in UZS (update as legislation changes)


def calculate_poa_fee(is_close_relative: bool = False, bhm: int = DEFAULT_BHM) -> dict:
    """
    Estimate state duty for a Power of Attorney (Ishonchnoma) for vehicle/property management.
    """
    multiplier = 0.5 if is_close_relative else 3.0
    duty = int(bhm * multiplier)
    return {
        "action": "Power of Attorney (Ishonchnoma)",
        "category": "Close Relative" if is_close_relative else "Other Person",
        "bhm_used": bhm,
        "multiplier": multiplier,
        "estimated_duty_uzs": duty,
    }


def calculate_real_estate_fee(area_sqm: float, is_tashkent_or_regional_center: bool = True, bhm: int = DEFAULT_BHM) -> dict:
    """
    Estimate state duty for real estate purchase/sale agreement based on total area (sq. m).
    """
    if area_sqm <= 100:
        multiplier = 1.0 if is_tashkent_or_regional_center else 0.5
    elif area_sqm <= 200:
        multiplier = 2.0 if is_tashkent_or_regional_center else 1.0
    else:
        multiplier = 3.0 if is_tashkent_or_regional_center else 1.5

    duty = int(bhm * multiplier)
    return {
        "action": "Real Estate Sale Agreement",
        "area_sqm": area_sqm,
        "bhm_used": bhm,
        "multiplier": multiplier,
        "estimated_duty_uzs": duty,
    }
