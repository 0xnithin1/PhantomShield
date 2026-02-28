import time
from collections import deque, defaultdict
from typing import Dict, List

class AnomalyDetector:
    def __init__(self):
        # store recent timestamps per supplier for velocity checks
        self.recent = defaultdict(lambda: deque())
        self.alerts = []

    def record_invoice(self, inv: Dict):
        now = inv.get("ts", time.time())
        supplier = inv.get("supplier")
        if supplier is None:
            return
        dq = self.recent[supplier]
        dq.append(now)
        # drop older than window (60s)
        window = 60
        while dq and dq[0] < now - window:
            dq.popleft()
        # simple velocity threshold
        if len(dq) > 20:
            self.alerts.append({"type": "velocity", "supplier": supplier, "count": len(dq), "ts": now})

    def add_alert(self, alert: Dict):
        self.alerts.append(alert)

    def get_alerts(self) -> List[Dict]:
        return list(self.alerts)
