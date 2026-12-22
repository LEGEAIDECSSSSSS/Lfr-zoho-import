import time
import requests
from app.csv_reader import read_leads
from app.validators import validate_lead_row
from app.deduplicator import deduplicate_leads

def run_import(csv_path, zoho_client=None, dry_run=True):
    rows = read_leads(csv_path)
    valid, invalid = [], 0
    for line, row in rows:
        lead, errors = validate_lead_row(row)
        if errors:
            print(f"Row {line}: invalid — {'; '.join(errors)}")
            invalid += 1
        else:
            valid.append((line, lead))

    unique, duplicate_lines = deduplicate_leads(valid)
    for line in duplicate_lines:
        print(f"Row {line}: skipped — duplicate within CSV.")

    summary = {"total": len(rows), "invalid": invalid,
               "duplicates": len(duplicate_lines), "already_in_zoho": 0,
               "created": 0, "would_create": 0, "failed": 0}

    for line, lead in unique:
        if dry_run:
            summary["would_create"] += 1
            print(f"Row {line}: valid — would create {lead['Last_Name']} at {lead['Company']}.")
            continue
        if zoho_client is None:
            raise ValueError("zoho_client is required when dry_run=False.")
        try:
            email, phone = lead.get("Email"), lead.get("Phone")
            if email and zoho_client.lead_exists(email, "email"):
                summary["already_in_zoho"] += 1
                print(f"Row {line}: skipped — email already in Zoho.")
                continue
            if phone and zoho_client.lead_exists(phone, "phone"):
                summary["already_in_zoho"] += 1
                print(f"Row {line}: skipped — phone already in Zoho.")
                continue
            lead_id = zoho_client.create_lead(lead)
            summary["created"] += 1
            print(f"Row {line}: created Zoho Lead {lead_id}.")
            time.sleep(0.2)
        except (requests.RequestException, RuntimeError) as error:
            summary["failed"] += 1
            print(f"Row {line}: import failed — {error}")

    print("\\nImport summary")
    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    return summary
