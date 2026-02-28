import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

from .fingerprint import fingerprint_invoice
from .graph import SCFGraph
from .anomaly import AnomalyDetector
from .utils import check_feasibility

app = FastAPI(title="SCF Fraud Prototype")

# in-memory stores for prototype
INVOICES = {}
FINGERPRINTS = {}  # fingerprint -> invoice_id
GRAPH = SCFGraph()
DET = AnomalyDetector()


class Invoice(BaseModel):
    invoice_id: str
    supplier: str
    buyer: str
    amount: float
    po_id: Optional[str] = None
    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_lines: Optional[List[dict]] = None
    ts: Optional[float] = None


@app.post("/ingest")
def ingest(inv: Invoice):
    payload = inv.dict()
    payload["ts"] = payload.get("ts") or time.time()
    fp = fingerprint_invoice(payload)
    # duplicate detection (simple cross-lender check simulation)
    if fp in FINGERPRINTS and FINGERPRINTS[fp] != payload["invoice_id"]:
        alert = {"type": "duplicate_fingerprint", "fingerprint": fp, "invoice_id": payload["invoice_id"], "existing": FINGERPRINTS[fp], "ts": time.time()}
        DET.add_alert(alert)
        # do not auto-accept
        raise HTTPException(status_code=400, detail={"error": "duplicate_invoice", "alert": alert})

    # feasibility check (mock uses empty PO/GRN for now)
    feas = check_feasibility(payload)
    if not feas["ok"]:
        DET.add_alert({"type": "feasibility", "invoice_id": payload["invoice_id"], "reasons": feas["reasons"], "ts": time.time()})

    # record
    INVOICES[payload["invoice_id"]] = payload
    FINGERPRINTS[fp] = payload["invoice_id"]
    GRAPH.add_invoice(payload)
    DET.record_invoice(payload)
    return {"status": "accepted", "invoice_id": payload["invoice_id"]}


@app.get("/alerts")
def get_alerts():
    return {"alerts": DET.get_alerts()}


@app.get("/graph/node/{node}")
def node_neighbors(node: str):
    return {"neighbors": GRAPH.neighbors(node)}


@app.get("/status")
def status():
    return {"invoices": len(INVOICES), "fingerprints": len(FINGERPRINTS), "alerts": len(DET.get_alerts())}
