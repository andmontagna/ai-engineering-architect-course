# System Design Principles for AI Systems

## 1. AI Systems vs Software Systems
AI systems differ because:
- behavior is probabilistic,
- performance degrades over time,
- data is a first-class dependency.

Architecture must explicitly account for these properties.

---

## 2. Core Components of an AI System
Typical components include:
- data ingestion
- feature processing
- model training
- model serving
- monitoring and feedback loops

Each component has distinct scaling and reliability needs.

---

## 3. Separation of Concerns
Mixing responsibilities leads to:
- brittle systems,
- unclear ownership,
- difficult debugging.

Clear boundaries improve maintainability and accountability.

---

## 4. Control Flow vs Data Flow
Understanding these is essential for reasoning about failure modes:
- who triggers what,
- where data is transformed,
- and where decisions are made.

---

## 5. Business Implications
Poor architectural choices increase:
- cost (operational),
- time (delivery),
- [friction (organizational)]

Good architecture encodes **organizational knowledge**.
