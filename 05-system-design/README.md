# Module 05 — System Design and Architecture

## Objectives
This module introduces system design principles applied to machine learning and AI systems.

By the end of this module, the learner will be able to:
- Decompose an AI system into architectural components
- Reason about responsibilities and boundaries
- Identify trade-offs in latency, scalability, and reliability
- Communicate architecture decisions clearly

---

## Module Structure

```
05-system-design/
├── README.md
├── architecture.md
├── theory/
│   └── system_design_principles.md
├── notebooks/
│   └── week5_system_decomposition.ipynb
└── exercises/
    └── challenge.md
```

---

## Theory Overview
The theory section covers:
- What makes ML systems different from traditional software
- Common architectural components in AI systems
- Separation of concerns and ownership
- Synchronous vs asynchronous flows
- Failure modes and trade-offs

---

## Business Context
AI systems are rarely isolated models.
They operate within **larger socio-technical systems** involving:
- users,
- business processes,
- data platforms,
- and operational constraints.

Good architecture reduces long-term cost, risk, and complexity.

---

## Hands-On Notebook
The notebook focuses on:
- system decomposition,
- explicit component responsibilities,
- data and control flow.

The goal is **architectural reasoning**, not implementation completeness.

---

## Expected Outputs
- Ability to reason about AI system architecture
- Clear mental models of system components
- Foundations for scalable and maintainable designs

---

## References
- “Designing Machine Learning Systems” — Chip Huyen
- Google ML System Design guides
- Architecture decision record (ADR) patterns
