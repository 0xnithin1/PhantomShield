import networkx as nx
from typing import Dict

class SCFGraph:
    def __init__(self):
        self.G = nx.DiGraph()

    def add_invoice(self, inv: Dict):
        supplier = inv.get("supplier")
        buyer = inv.get("buyer")
        inv_id = inv.get("invoice_id")
        if supplier and buyer:
            self.G.add_node(supplier, type="supplier")
            self.G.add_node(buyer, type="buyer")
            self.G.add_edge(supplier, buyer, invoice_ids=self.G.get_edge_data(supplier, buyer, default={}).get("invoice_ids", []) + [inv_id])

    def neighbors(self, node):
        return list(self.G.neighbors(node))
