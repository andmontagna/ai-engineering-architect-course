# Experimentation and Reproducibility in ML Systems

## 1. Why Reproducibility Matters
In industrial ML systems, models are not evaluated once, but continuously.

Without reproducibility:
- Results cannot be trusted
- Debugging becomes impossible
- Model regressions cannot be explained

Reproducibility is therefore a **precondition for accountability**.

---

## 2. Sources of Non-Determinism
Common causes:
- Random initialisation
- Data shuffling
- Parallel computation
- Hardware differences

Mitigation strategies:
- Fixed random seeds
- Explicit data splits
- Controlled environments

---

## 3. What Is an Experiment?
An experiment is defined by:
- Code version
- Data version
- Hyperparameters
- Metrics
- Artifacts (models, plots, logs)

Tracking only metrics is insufficient.

---

## 4. Experiment Tracking
Experiment tracking systems (e.g. MLflow) provide:
- Centralised storage
- Comparability
- Auditability
- Collaboration across teams

Architectural implication:
Experiment tracking is a **shared platform service**, not a notebook feature.

---

## 5. Business Implications
From a business perspective:
- Reproducible experiments reduce delivery risk
- They enable informed go/no-go decisions
- They support compliance and post-mortem analysis

Senior engineers must treat experimentation as part of system design.
