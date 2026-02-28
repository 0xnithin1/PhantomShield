from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_ingest_and_alerts():
    inv = {
        "invoice_id": "test-1",
        "supplier": "S1",
        "buyer": "B1",
        "amount": 1000.0,
        "po_id": "PO-1",
        "invoice_number": "INV-1",
        "invoice_date": "2026-03-01"
    }
    r = client.post("/ingest", json=inv)
    assert r.status_code == 200
    st = client.get("/status").json()
    assert st["invoices"] >= 1
