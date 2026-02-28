"""Generate and POST sample invoices to the ingest endpoint.

Usage: python sample_data/generate_sample.py --count 100
"""
import argparse
import random
import time
import uuid
import requests

LENDERS = ["LenderA", "LenderB"]
SUPPLIERS = [f"Supplier_{i}" for i in range(1, 6)]
BUYERS = [f"Buyer_{i}" for i in range(1, 4)]


def make_invoice(i):
    supplier = random.choice(SUPPLIERS)
    buyer = random.choice(BUYERS)
    amount = round(random.uniform(1000, 50000), 2)
    return {
        "invoice_id": str(uuid.uuid4()),
        "supplier": supplier,
        "buyer": buyer,
        "amount": amount,
        "po_id": f"PO-{random.randint(1,20)}",
        "invoice_number": f"INV-{i}",
        "invoice_date": time.strftime("%Y-%m-%d"),
        "ts": time.time()
    }


def main(count, url):
    for i in range(count):
        inv = make_invoice(i)
        # occasionally fabricate duplicates to exercise detection
        if random.random() < 0.02:
            # pick an existing invoice fingerprint by resubmitting the same payload
            inv = make_invoice(i)
            inv["invoice_number"] = "DUPLICATE-TEST"
        try:
            r = requests.post(url + "/ingest", json=inv, timeout=5)
            print(i, r.status_code, r.text)
        except Exception as e:
            print("error", e)
        time.sleep(0.05)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--url", type=str, default="http://127.0.0.1:8000")
    args = parser.parse_args()
    main(args.count, args.url)
