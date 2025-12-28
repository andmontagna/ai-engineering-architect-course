# Fine-Tuning and Optimisation Principles

### 1. What Adaptation Does (Control Plane)
Adaptation focuses on:
- retrieval parameters,
- prompt structure,
- routing and policies.

Properties:
- fast to iterate,
- reversible,
- auditable without inspecting model internals.

---

## 2. What Fine-Tuning Does (Model Plane)
Fine-tuning updates model parameters to:
- improve task alignment,
- reduce prompt complexity,
- stabilise outputs.

Properties:
- expensive,
- slow,
- difficult to audit,
- creates new model artifacts.

It does not add new factual knowledge reliably.

---

## 3. What Each Mechanism Solves

| Problem Type | Adaptation | Fine-Tuning |
|-------------|-----------|-------------|
| Hallucinations due to missing context | y | n |
| Knowledge freshness | y | n |
| Citation and compliance requirements | y | n |
| Stable task-specific behaviour | limited | y |
| Latency and prompt size constraints | n | y |

---

## 4. Industry Practice
Most enterprise GenAI systems:
1. start with RAG,
2. optimise via adaptation,
3. consider fine-tuning only when adaptation is insufficient.

This order minimises risk and cost.