# Module 01 — Foundations of Machine Learning for AI Systems

## Objectives
This module introduces the foundational concepts of Machine Learning that underpin
all subsequent ML engineering and AI architecture decisions.

By the end of this module, the learner will be able to:
- Explain the bias–variance trade-off and its implications in production systems
- Understand the role of loss functions and regularisation
- Relate model evaluation metrics to real business KPIs
- Frame ML problems in a business-oriented, decision-driven way

---

## Module Structure
```
01-foundations/
├── README.md
├── theory/
│   └── ml_foundations.md
├── notebooks/
│   └── week1_ml_foundations.ipynb
└── exercises/
    └── challenge.md
```
---

## Theory Overview
The theory section covers:
- Bias–variance trade-off
- Generalisation and overfitting
- Loss functions and optimisation
- Regularisation techniques
- Foundations of supervised learning

Each concept is explicitly connected to **engineering decisions** and **business risk**.

---

## Business Context
Most real-world ML systems are deployed to support **business decisions**, not to maximise
abstract metrics.

This module frames ML foundations through questions such as:
- What is the cost of a wrong prediction?
- Who is affected by model errors?
- How do model assumptions translate into financial or operational risk?

---

## Hands-On Notebook
The notebook introduces a **generic binary classification template** suitable for
multiple business domains (e.g. churn, fraud, risk assessment).

Focus:
- Baseline modelling
- Metric selection aligned with business costs
- Interpretation of results for stakeholders

---

## Challenge
Design a classifier whose decision threshold is optimised for **asymmetric business costs**.

Deliverables:
- Metric comparison
- Threshold analysis
- Short written justification

---

## Expected Outputs
- Clear understanding of ML foundations
- Reusable notebook template
- Ability to explain ML trade-offs in business terms

---

## References
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*
- Bishop — *Pattern Recognition and Machine Learning*
- Scikit-learn documentation
