# Minimal AI System Architecture (Week 5)

This diagram represents the minimal AI system decomposed in
`week5_system_decomposition.ipynb`.

The goal is not to prescribe a production-ready architecture,
but to make **component responsibilities and data flow explicit**.

---

## High-Level Architecture

```mermaid
flowchart LR
    A[Data Ingestion<br/>Service]
    B[Feature Engineering<br/>Service]
    C[Model Serving<br/>Service]
    D[Monitoring<br/>Service]

    A --> B
    B --> C
    C --> D

    style A fill:#e3f2fd,color:#FFFFFF
    style B fill:#e8f5e9,color:#FFFFFF
    style C fill:#fff3e0,color:#FFFFFF
    style D fill:#fce4ec,color:#FFFFFF
```

#### Data Ingestion Service
Raw data from external sources - No business or ML logic - batch or streaming.

#### Feature Engineering Service
Raw data into model-ready features - Shared logic between training and serving - Critical for consistency

#### Model Serving Service
Performs inference - Stateless and latency-sensitive - Independently scalable

#### Monitoring Service
Observes inputs, outputs, and system behavior - Produces signals, not decisions - Enables governance and risk management