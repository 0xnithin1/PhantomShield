# IntelliTrace Hackathon 2026: Idea Submission
**Track:** Multi-Tier Supply Chain Fraud Detection and Management
**Project Name:** PhantomShield 

---

### 1. Problem Statement
In multi-tier supply chain finance (Tier 1 → Tier 2 → Tier 3), malicious actors exploit siloed banking data and asynchronous monitoring to orchestrate cascading fraud. As explicitly highlighted in the hackathon scenario, a Tier 1 supplier fabricating 340 phantom invoices can expose lenders to ~$47M in cascading losses. 

Traditional rule-based systems and 3-way matching fail completely against this vector. Why? Because each fabricated invoice is designed to appear structurally and fundamentally legitimate in isolation. The fraud only becomes visible when analyzed through complex, multi-hop network-level correlation. Currently, cross-tier financing allows the same fabricated asset to be refinanced repeatedly, multiplying exposure while remaining undetected by individual factoring institutions and decentralized platforms like TReDS.

### 2. Solution Approach
**PhantomShield** is a real-time, pre-disbursement early warning system engineered specifically to neutralize multi-tier SCF fraud using a triad of Agentic Large Language Models (LLMs), Graph Neural Networks (GNNs), and Zero-Knowledge Proofs (ZKPs). 

Our architecture systematically hits every expected outcome of the problem statement:

* **PO/GRN/Delivery Validation & Feasibility Metrics:** A specialized **Data Validation LLM Agent** standardizes inputs, while an **External Intelligence Agent** syncs with the Indian Digital Public Infrastructure (GSTN APIs) to validate e-invoices, IRNs, and HSN codes. It deploys advanced feasibility metrics (e.g., matching claimed invoice volumes against a supplier's historically declared manufacturing capacity to mathematically flag physical impossibility).
* **Buyer-Supplier Network Topology Mapping (GNNs):** We utilize spatial-temporal Graph Neural Networks to continuously map the multi-tier supply network. The GNN algorithm instantly detects unnatural circular trading loops (Company A → Company B → Company A) and dense synthetic shell company clusters created specifically to pass invoices up the chain.
* **Velocity/Sequencing Anomalies & Cash Monitoring:** The **Network Analytics Agent** evaluates temporal dynamics. It spots velocity anomalies (abnormal spikes in invoice submissions from dormant Tier 3 suppliers) and monitors downstream cash collection workflows to flag sequencing impossibilities.
* **Cross-Lender Duplicate Detection (ZKPs):** To solve duplicate financing across multiple lenders without violating banking data privacy or exposing competitive client ledgers, we deploy ZKP-backed Cryptographic Fingerprinting. Lenders share one-way secure hashes of invoice parameters (GSTINs, amounts, dates). The system instantly blocks a duplicate submission at NBFC "B" if it was already financed by Bank "A", securely providing cross-lender duplicate detection.
* **Pre-Disbursement Early Warning & Explainability:** The system enforces latency discipline to block transactions *before* disbursement. For regulatory compliance (RBI guidelines), we integrate Explainable AI (SHAP variables), which translates mathematical risk into plain-language Suspicious Activity Reports (SARs) for human compliance officers via an interactive, automated dashboard.

### 3. Implementation Plan
Our implementation roadmap aligns perfectly with the hackathon's "Prototype Development" phase (Mar 6 – Apr 6, 2026), ensuring a highly functional, scalable, and demo-ready product for the Jury Evaluation.

**Phase 1: Ingestion & Digital Validation Foundation (Week 1)**
* Develop the core **Ingest API** (FastAPI) to accept simulated structured invoice payloads (matching the 340-invoice batch scenario).
* Engineer the prompt architecture (Bento-Box constraints, Context-Aware Decomposition) for the **Data LLM Agent** to validate against mocked PO/GRN databases.

**Phase 2: Network Topology & GNN Integration (Week 2)**
* Construct the in-memory directed graph of a mocked multi-tier supplier network.
* Deploy lightweight node-aggregation algorithms to identify circular trading topologies and establish baseline velocity thresholds.

**Phase 3: Cryptographic Deduplication (Week 3)**
* Develop the localized **Fingerprinting Service**, transforming distinct metadata fields into irreversible hashes. 
* Simulate the decentralized registry (mocked TReDS node) to execute collision-detection, proving cross-lender duplicate blocking without payload exposure.

**Phase 4: Orchestration & Explainable AI Dashboard (Week 4)**
* Integrate the Multi-Agent orchestrator to synthesize API mismatches, ZKP hits, and GNN flags into a cohesive "Block" or "Approve" decision.
* Build the frontend **XAI Dashboard** utilizing SHAP analogies, providing clear, natural-language forensic reasoning to the final human adjudicator. 
* Finalize the end-to-end integration tests using the simulated $47M fraud dataset attack vectors.
