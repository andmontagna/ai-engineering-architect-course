# Data Architecture — AI System View (Week 6)

This diagram extends the minimal system architecture from Week 5
by making **data flows, storage layers, and responsibilities explicit**.

The goal is to show *where data lives*, *how it moves*, and *who owns it*.

---

## High-Level Data Architecture

```mermaid
flowchart LR
    A[External Data Sources]
    B[Ingestion Layer]
    C[Raw Data Store<br/>(Immutable)]
    D[Feature Processing]
    E[Feature Store]
    F[Model Training]
    G[Model Serving]
    H[Monitoring & Logging]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    G --> H
```

#### Ingestion Layer
Handles batch or streaming inputs - No business logic - Responsible for schema validation

#### Raw Data Store
Immutable, append-only - Enables reproducibility and audits - Foundation for retraining and backfills

#### Feature Processing
Transforms raw data into reusable features - Shared logic between training and inference

#### Feature Store
Centralized access to validated features - Prevents training–serving skew - Key scalability component

#### Training vs Serving
Training consumes historical feature snapshots - Serving consumes low-latency feature views

#### Monitoring
Observes both data and predictions - Feeds governance and retraining decisions