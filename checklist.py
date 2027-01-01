"""
Notarius-SI: Legal Due Diligence Checklists
Helps citizens and notary assistants verify essential documents before signing.
"""

CHECKLISTS = {
    "real_estate_purchase": [
        "Verify seller's passport / ID card and marital status (spousal consent if acquired during marriage).",
        "Check Cadastral Passport (Kadastr pasporti) and confirm no illegal alterations exist.",
        "Confirm absence of liens, arrests, or bans (taqiq va xatlov yo'qligi) via e-notarius.",
        "Verify zero debt certificates for utilities (electricity, gas, water, heating) and property tax.",
        "Check list of registered residents (propiska) in the property.",
    ],
    "power_of_attorney": [
        "Verify grantor's (ishonch bildiruvchi) original passport / ID card.",
        "Verify attorney-in-fact's (ishonchli vakil) passport / ID copy.",
        "Check original ownership document (vehicle tech passport or property cadastre).",
        "Confirm kinship documents (birth/marriage certificate) if applying for close-relative fee discount.",
    ],
}


def get_checklist(action_type: str) -> list[str]:
    """Return the verification checklist for a given notarial action."""
    return CHECKLISTS.get(action_type, [])
