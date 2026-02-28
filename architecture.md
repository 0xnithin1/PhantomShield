# Architecture Overview

This document describes the architecture of the Multi-Tier Supply Chain Finance (SCF) Fraud Detection prototype prepared for the hackathon. The design focuses on pre-disbursement detection of fabricated or phantom invoices in multi-tier buyer-supplier networks and on enabling cross-lender correlation with minimal changes to existing lender workflows.

Key goals

- Detect invoices that look individually legitimate but become fraudulent when correlated across tiers or lenders.
- Provide early warning prior to disbursement using deterministic fingerprints, network-aware checks, sequencing/velocity detection, and feasibility validation against PO/GRN records.
- Offer a practical upgrade path to production (streaming persistence, secure cross-lender exchange, scalable stateful processing).

High-level components

- Ingest API: accepts candidate invoices for pre-disbursement checks and returns acceptance or an early-warning alert.
- Fingerprint service: produces deterministic, lender-agnostic fingerprints for duplicate detection across participants.
- PO / GRN store (mocked in prototype): used to validate feasibility of invoices against purchase orders and goods-receipt notes.
- Graph Builder: constructs a directed buyer-supplier topology to enable multi-hop correlation and cascade detection.
- Anomaly Detector: applies duplicate checks, velocity/sequencing rules, feasibility heuristics, and network-consistency checks to generate alerts.
- Alerting & Dashboard: exposes alerts for human review and provides drill-down to invoice, PO, GRN, and graph paths.
- Cross-lender Exchange (extension): secure exchange (e.g., encrypted Kafka topic or dedicated API) to share fingerprints and aggregated signals across lenders.

Architecture diagram

```mermaid
flowchart LR
  subgraph DataPlane
    A[Client / Lender]
    B[Ingest API]
    C[Fingerprint Service]
    D[PO / GRN Store]
    E[Graph Builder]
    F[Anomaly Detector]
    G[Alerting / Dashboard]
    H[Data Lake / Event Store]
  end

  A -->|Invoice JSON| B
  B --> C
  B --> D
  C --> F
  D --> F
  B --> E
  E --> F
  F --> G
  F --> H

  subgraph Exchange [Cross-Lender Exchange]
    X[Fingerprint Exchange / Secure Topic]
  end
  C --- X
  X --- C

  style Exchange fill:#f8f9fa,stroke:#333,stroke-width:1px
```

Notes on the diagram

- The ingest path is synchronous to support pre-disbursement blocking or early-warning responses.
- The fingerprint exchange is designed to avoid sharing invoice contents: lenders exchange salted fingerprints and aggregated alerts only.
- Long-term storage (Data Lake / Event Store) supports retrospective network analysis and model training to improve detection precision.

Production considerations

- Persistence: migrate in-memory stores to Postgres/Timescale for historical queries and Kafka for cross-lender streaming.
- Privacy & Governance: share only salted fingerprints and hashed metadata; implement strict access controls and audit logs.
- Stateful processing: replace in-process velocity windows with stream processors (Flink, Kafka Streams) for robust correctness at scale.
