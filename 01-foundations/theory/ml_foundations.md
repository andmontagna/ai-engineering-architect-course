# Machine Learning Foundations

## 1. Bias–Variance Trade-off
Bias measures error due to overly simplistic assumptions.
Variance measures sensitivity to data fluctuations.

In production systems:
- High bias → systematically wrong decisions
- High variance → unstable behaviour across time or segments

Architectural implication:
Simpler models may be preferred when stability and explainability are critical.

---

## 2. Generalisation and Overfitting
A model generalises when it performs well on unseen data.

Key risks:
- Training-serving skew
- Non-representative datasets
- Data leakage

Engineering implication:
Evaluation pipelines must reflect deployment conditions.

---

## 3. Loss Functions
The loss function defines **what the model is optimised for**.

Examples:
- Log loss → probabilistic correctness
- Hinge loss → margin maximisation
- Custom losses → business-aligned optimisation

Business implication:
Choosing a loss is equivalent to encoding business priorities.

---

## 4. Regularisation
Regularisation constrains model complexity.

Common techniques:
- L1 / L2 penalties
- Early stopping
- Feature selection

Engineering implication:
Regularisation improves robustness and reduces maintenance risk.

---

## 5. From Metrics to Decisions
Accuracy is rarely sufficient.

In business settings:
- False positives and false negatives have different costs
- Threshold selection is a decision problem, not a modelling one

This distinction is critical for senior ML engineers and architects.
