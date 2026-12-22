from app.validators import validate_lead_row

def test_valid_lead():
    row = {"First Name":"Ada", "Last Name":"Okafor", "Company":"Sunrise",
           "Email":"ADA@EXAMPLE.COM", "Phone":"08012345678"}
    lead, errors = validate_lead_row(row)
    assert errors == []
    assert lead["Last_Name"] == "Okafor"
    assert lead["Email"] == "ada@example.com"
    assert lead["Phone"] == "+2348012345678"

def test_missing_last_name():
    row = {"First Name":"Ada", "Last Name":"", "Company":"Sunrise",
           "Email":"ada@example.com", "Phone":""}
    lead, errors = validate_lead_row(row)
    assert lead is None
    assert "Last Name is missing" in errors

def test_contact_method_required():
    row = {"First Name":"Ada", "Last Name":"Okafor", "Company":"Sunrise",
           "Email":"", "Phone":""}
    lead, errors = validate_lead_row(row)
    assert lead is None
    assert "No usable email or phone" in errors
