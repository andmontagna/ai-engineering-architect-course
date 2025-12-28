# Model Adaptation Architecture — (Week 8)

This diagram extends the RAG architecture by explicitly introducing
**model adaptation and optimisation stages**.

We introduces a **conceptual separation** between:
- **Adaptation (control plane)**: changes how the system uses the model
- **Fine-Tuning (model plane)**: changes the model itself

The goal is to clarify:
- where fine-tuning and adaptation occurs,
- how adapted models are deployed and governed.

Components highlighted in **light blue** are explicitly exercised in the Week 8 notebook.
Other colored nodes represent week 7 components.
Uncolored nodes represent architectural context.

---

## High-Level Adaptation Architecture

```mermaid
flowchart LR
    U[User / Client]
    A[API Layer]

    %% RAG path
    Q[Query Processing]
    R[Retriever]
    I[Index / Vector Store]
    C[Context Builder]

    %% Models
    BM[Base Model]
    FT[Fine-Tuning / Adaptation]
    AM[Adapted Model]

    %% Serving
    S[Serving & Routing Layer]
    P[Post-processing]
    M[Monitoring & Evaluation]

    %% RAG flow
    U --> A --> Q --> R
    R --> I
    I --> R
    R --> C --> S

    %% Adaptation flow
    BM --> FT --> AM --> S

    %% Response flow
    S --> P --> A --> U

    %% Monitoring
    S --> M
    R --> M
    AM --> M

    %% Highlight Week 8 focus
    style BM fill:#66a1ff,stroke:#1e88e5,stroke-width:2px,color:#333
    style FT fill:#66a1ff,stroke:#1e88e5,stroke-width:2px,color:#333
    style AM fill:#66a1ff,stroke:#1e88e5,stroke-width:2px,color:#333

    %% Highlight Week 7 focus
    style Q fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style R fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style I fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style C fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
```

## Notes

- **Fine-tuning and RAG are complementary**, not mutually exclusive.
- Fine-tuning optimises *behaviour*; RAG extracts *knowledge*.
- Architectural decisions here consider **long-term cost, risk, and governance**.
- Adaptation strategies must be revisited periodically as data and business needs evolve.

| **Component** | **Role in the System** | **Design Trade-offs** |
|--------|------|----|
| **Base Model** | General-purpose foundation model provides broad capabilities across many tasks | High inference cost |
| **Training Data (Task-Specific)** | Defines what the adapted model learns | Data quality strongly impacts outcomes |
| **Fine-Tuning / Adaptation** | Aligns model behaviour to a specific task and updates model | Expensive |
| **Adapted Model** | Task-specialised model | Reduced generality - harder to repurpose |
| **Serving Layer** | Routes requests to base+RAG or adapted model | Added complexity in routing logic |
| **RAG Pipeline** | External knowledge grounding | Higher latency and prompt complexity |
| **Monitoring & Evaluation** | Detects degradation and misalignment - Tracks performance, drift, and failure modes | Requires labels and metrics |
---

