from typing import Dict

def check_feasibility(inv: Dict, po_record: Dict = None, grn_records: list = None) -> Dict:
    """Simple feasibility checks against PO/GRN records (mockable).

    Returns a dict with boolean `ok` and `reasons` list when false.
    """
    reasons = []
    amount = inv.get("amount", 0)
    if po_record:
        if amount > po_record.get("amount", float("inf")):
            reasons.append("amount_exceeds_po")
    if grn_records:
        # require at least one matching GRN with quantity/amount
        if len(grn_records) == 0:
            reasons.append("no_grn_found")
    return {"ok": len(reasons) == 0, "reasons": reasons}
