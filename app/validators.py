import re
from app.phone_cleaner import normalize_nigerian_phone

def clean_text(value):
    return (value or "").strip()

def validate_lead_row(row: dict) -> tuple[dict | None, list[str]]:
    first = clean_text(row.get("First Name"))
    last = clean_text(row.get("Last Name"))
    company = clean_text(row.get("Company"))
    email = clean_text(row.get("Email")).lower()
    raw_phone = clean_text(row.get("Phone"))
    errors = []
    if not last:
        errors.append("Last Name is missing")
    if not company:
        errors.append("Company is missing")
    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        errors.append("Email format is invalid")
    phone = ""
    if raw_phone:
        try:
            phone = normalize_nigerian_phone(raw_phone)
        except ValueError as error:
            errors.append(str(error))
    if not email and not phone:
        errors.append("No usable email or phone")
    if errors:
        return None, errors
    lead = {"Last_Name": last, "Company": company}
    if first:
        lead["First_Name"] = first
    if email:
        lead["Email"] = email
    if phone:
        lead["Phone"] = phone
    return lead, []
