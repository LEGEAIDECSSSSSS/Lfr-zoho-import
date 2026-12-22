from app.deduplicator import deduplicate_leads

def test_duplicate_email_removed():
    rows = [(2, {"Email":"ada@example.com", "Phone":"+2348010000001"}),
            (3, {"Email":"ADA@example.com", "Phone":"+2348020000002"})]
    unique, duplicates = deduplicate_leads(rows)
    assert len(unique) == 1
    assert duplicates == [3]

def test_duplicate_phone_removed():
    rows = [(2, {"Email":"a@example.com", "Phone":"+2348010000001"}),
            (3, {"Email":"b@example.com", "Phone":"+2348010000001"})]
    unique, duplicates = deduplicate_leads(rows)
    assert len(unique) == 1
    assert duplicates == [3]
