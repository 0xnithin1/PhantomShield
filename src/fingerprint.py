import hashlib
import json
from typing import Dict

def fingerprint_invoice(inv: Dict) -> str:
    """Create a stable fingerprint for an invoice across lenders.

    Uses key invoice fields that should be invariant: supplier, buyer, po_id,
    invoice_date, amount, and invoice_number (if present).
    """
    keys = [
        inv.get("supplier", ""),
        inv.get("buyer", ""),
        str(inv.get("po_id", "")),
        str(inv.get("invoice_number", "")),
        str(inv.get("amount", "")),
        str(inv.get("invoice_date", "")),
    ]
    s = "|".join(keys)
    h = hashlib.sha256(s.encode("utf-8")).hexdigest()
    return h
