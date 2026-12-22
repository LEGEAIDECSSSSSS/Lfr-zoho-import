def deduplicate_leads(leads):
    """Keep first record; duplicate if normalised email OR phone was seen."""
    emails, phones, unique, duplicate_lines = set(), set(), [], []
    for line_number, lead in leads:
        email = (lead.get("Email") or "").strip().lower()
        phone = (lead.get("Phone") or "").strip()
        if (email and email in emails) or (phone and phone in phones):
            duplicate_lines.append(line_number)
            continue
        if email:
            emails.add(email)
        if phone:
            phones.add(phone)
        unique.append((line_number, lead))
    return unique, duplicate_lines
