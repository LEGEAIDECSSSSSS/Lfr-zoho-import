import re

def normalize_nigerian_phone(raw_phone: str) -> str:
    """Return +234XXXXXXXXXX for supported Nigerian phone formats."""
    if raw_phone is None or not str(raw_phone).strip():
        return ""
    if not re.fullmatch(r"[+\d\s()\-]+", str(raw_phone)):
        raise ValueError(f"Invalid characters in phone number: {raw_phone}")

    digits = re.sub(r"\D", "", str(raw_phone))
    if digits.startswith("00"):
        digits = digits[2:]
    if digits.startswith("0") and len(digits) == 11:
        digits = "234" + digits[1:]
    elif digits.startswith("234") and len(digits) == 13:
        pass
    elif len(digits) == 10:
        digits = "234" + digits
    else:
        raise ValueError(f"Unrecognised Nigerian phone number: {raw_phone}")
    if len(digits) != 13 or not digits.startswith("234"):
        raise ValueError(f"Invalid Nigerian phone number: {raw_phone}")
    return "+" + digits
