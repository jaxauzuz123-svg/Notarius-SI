"""
Notarius-SI CLI — Entry point for testing fee calculations and legal checklists.
"""

from calculator import calculate_poa_fee, calculate_real_estate_fee
from checklist import get_checklist


def main():
    print("=== Notarius-SI (v0.1.0 MVP) ===\n")

    # 1. Sample Power of Attorney calculation
    poa = calculate_poa_fee(is_close_relative=True)
    print(f"[Fee Estimate] {poa['action']} ({poa['category']}): {poa['estimated_duty_uzs']:,} UZS")

    # 2. Sample Real Estate calculation
    real_estate = calculate_real_estate_fee(area_sqm=85.5, is_tashkent_or_regional_center=True)
    print(f"[Fee Estimate] {real_estate['action']} ({real_estate['area_sqm']} sq.m): {real_estate['estimated_duty_uzs']:,} UZS\n")

    # 3. Sample Real Estate Due Diligence Checklist
    print("[Checklist] Real Estate Purchase Due Diligence:")
    for idx, item in enumerate(get_checklist("real_estate_purchase"), start=1):
        print(f"  {idx}. {item}")


if __name__ == "__main__":
    main()
