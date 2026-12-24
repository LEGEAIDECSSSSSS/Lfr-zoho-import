import os
from pathlib import Path
from dotenv import load_dotenv
from app.importer import run_import
from app.zoho_client import ZohoClient


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

def main():
    csv_path = BASE_DIR / "data" / "lagos_coffee_expo.csv"
    dry_run = os.getenv("DRY_RUN", "true").strip().lower() == "true"
    if dry_run:
        print("DRY RUN: no records will be sent to Zoho.")
        run_import(csv_path, dry_run=True)
    else:
        print("LIVE MODE: records may be created in Zoho CRM.")
        run_import(csv_path, zoho_client=ZohoClient(), dry_run=False)

if __name__ == "__main__":
    main()