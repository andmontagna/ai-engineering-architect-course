# RAG Architecture

This diagram describes a minimal Retrieval-Augmented Generation (RAG) system.
The focus is on component responsibilities and data flow, not specific tools.

Components highlighted in **blue** are:
- explicitly implemented or exercised in the Week 7 notebook,
- fully inspectable and auditable.

Uncolored components are:
- part of the target system architecture,
- introduced conceptually and implemented in later modules.


---

## High-Level RAG Architecture

```mermaid
flowchart LR
    U[User / Client]
    A[API Layer]
    Q[Query Processing<br/>-normalize, classify-]
    R[Retriever<br/>-lexical/vector/hybrid-]
    I[Index / Vector Store]
    C[Context Builder<br/>-chunking, prompt assembly-]
    G[Generator<br/>-LLM-]
    P[Post-processing<br/>-format, safety checks-]
    M[Monitoring & Logging]

    U --> A --> Q --> R
    R --> I
    I --> R
    R --> C --> G --> P --> A --> U
    A --> M
    R --> M
    G --> M

    %% Highlight components implemented in the notebook
    style Q fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style R fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style I fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style C fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
    style G fill:#e3f2fd,stroke:#1e88e5,stroke-width:2px,color:#333
```

| **Layer**               | **Description**                                                                                   |
|-------------------------|---------------------------------------------------------------------------------------------------|
| **API Layer**           | Receives requests and enforces authentication/limits - Defines response contract for clients      |
| **Query Processing**    | Normalizes user input - Optionally routes to retrieval strategies                                  |
| **Retriever**           | Retrieves relevant chunks given the query - Major driver of answer quality and latency            |
| **Index / Vector Store**| Stores document representations (text + embeddings/terms) - Must support updates and versioning   |
| **Context Builder**     | Selects and formats retrieved chunks for the generator - Enforces context limits and citations     |
| **Generator**           | Produces the final answer grounded on retrieved context                                           |
| **Post-processing**     | Applies formatting, safety checks, and citation formatting                                         |
| **Monitoring & Logging**| Captures retrieval quality signals, latency, and failure modes - Enables governance and iterative improvement |

More advanced patterns (re-ranking, caching, feedback loops) are introduced later.