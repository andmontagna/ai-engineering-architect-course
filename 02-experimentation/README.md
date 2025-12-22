# Module 02 — Experimentation and Reproducibility

## Objectives
This module focuses on designing **reproducible, traceable, and comparable**
machine learning experiments, a core requirement for senior ML engineers
and AI architects.

By the end of this module, the learner will be able to:
- Structure ML experiments in a systematic way
- Track models, parameters, metrics, and artifacts
- Ensure reproducibility across runs and environments
- Understand experimentation as a governance and risk-reduction tool

---

## Module Structure
```
02-experimentation/
├── README.md
├── theory/
│   └── experimentation_principles.md
├── notebooks/
│   └── week2_experimentation.ipynb
└── exercises/
    └── challenge.md
```
---

## Theory Overview
The theory section covers:
- Why ad-hoc experimentation fails at scale
- Determinism, randomness, and reproducibility
- Experiment tracking concepts
- Separation between code, data, configuration, and results

Each concept is linked to **engineering discipline** and **organizational maturity**.

---

## Business Context
In production environments:
- Decisions must be justified and auditable
- Model regressions have financial and reputational costs
- Experiments must be reproducible to support governance and compliance

Experiment tracking is therefore not a convenience, but a **business safeguard**.

---

## Hands-On Notebook
The notebook introduces:
- A reproducible experiment workflow
- Parameterized training runs
- Metric comparison across experiments
- Artifact logging

The example extends the **generic classification template** introduced in Week 1.

---

## Challenge
Design an experiment comparison workflow that allows a team to
**objectively select a model version** based on both metrics and constraints.

---

## Expected Outputs
- A structured experimentation workflow
- Reproducible experiment runs
- Clear comparison logic between models

---

## References
- MLflow documentation
- Papers on reproducibility in ML
- Google ML Engineering best practices
