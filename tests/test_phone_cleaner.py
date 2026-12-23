import pytest
from app.phone_cleaner import normalize_nigerian_phone

@pytest.mark.parametrize("raw, expected", [
    ("08012345678", "+2348012345678"),
    ("8012345678", "+2348012345678"),
    ("2348012345678", "+2348012345678"),
    ("+234 801 234 5678", "+2348012345678"),
    ("002348012345678", "+2348012345678"),
])
def test_supported_formats(raw, expected):
    assert normalize_nigerian_phone(raw) == expected

def test_empty_phone():
    assert normalize_nigerian_phone("") == ""

def test_invalid_phone():
    with pytest.raises(ValueError):
        normalize_nigerian_phone("12345")

def test_none_phone():
    assert normalize_nigerian_phone(None) == ""

def test_phone_containing_letters():
    with pytest.raises(ValueError):
        normalize_nigerian_phone("abc08012345678")

def test_wrong_country_code():
    with pytest.raises(ValueError):
        normalize_nigerian_phone("2548012345678")

