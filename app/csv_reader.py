import csv
from pathlib import Path

EXPECTED_COLUMNS = {"First Name", "Last Name", "Company", "Email", "Phone"}

def read_leads(csv_path: Path) -> list[tuple[int, dict]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    with csv_path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        missing = EXPECTED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError("CSV is missing columns: " + ", ".join(sorted(missing)))
        return [(n, row) for n, row in enumerate(reader, start=2)]
