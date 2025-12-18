def detect_issuer(text: str) -> str:
    text = text.lower()

    if "hdfc bank credit card" in text:
        return "HDFC"
    if "icici bank credit card" in text:
        return "ICICI"
    if "american express" in text:
        return "AMEX"
    if "chase.com" in text or "visa credit card:" in text:
        return "CHASE"
    if "wells fargo" in text:
        return "WELLS_FARGO"

    raise ValueError("Unsupported or unknown issuer")
