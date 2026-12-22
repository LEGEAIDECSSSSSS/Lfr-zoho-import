# LFR Group 1 — Zoho CSV Importer

Python application for cleaning a CSV and importing only new Leads into Zoho CRM.

## Setup
- Python 3.10+
- Create/activate a virtual environment.
- Install: `python -m pip install -r requirements.txt`
- Copy `.env.example` to `.env` and fill credentials privately.
- Put the CSV at `data/lagos_coffee_expo.csv`.
- Keep `DRY_RUN=true` while testing.
- Run `python -m pytest -v`, then `python main.py`.

## Team split
- CJ: project setup, CSV reading, validation, Nigerian phone normalisation, in-file deduplication and tests.
- Tosin: Zoho OAuth, access-token generation, search existing Leads, create Leads and API error handling.
- Both: integration, live test, review, evidence and final documentation.

## Safety and assumptions
Never commit `.env` or OAuth secrets. Confirm the Zoho data-centre domains, OAuth scopes, search behaviour and mandatory Lead fields in the actual organisation. Starter CSV headings: First Name, Last Name, Company, Email, Phone. Last Name and Company are required; at least one usable Email or Phone is required. Exact email/phone matching is used for duplicates.
