# Monitoring Principles for ML Systems

## 1. Why Monitoring Is Different for ML
Traditional software monitoring focuses on:
- uptime
- latency
- error rates

ML systems additionally require monitoring:
- input data characteristics
- prediction distributions
- model performance over time

---

## 2. Types of Drift

### Data Drift
Changes in the distribution of input features.

### Concept Drift
Changes in the relationship between inputs and target.

Both can degrade performance without triggering system errors.

---

## 3. What to Monitor
At minimum:
- system metrics (latency, throughput)
- data statistics (means, variances)
- prediction distributions
- business KPIs (when labels are delayed)

---

## 4. Alerting
Alerts should be:
- actionable
- interpretable
- tied to business risk

Over-alerting reduces trust and increases operational cost.
Tradeoff required.

---

## 5. Business Implications
Monitoring enables:
- early detection of failures,
- informed rollback decisions,
- regulatory compliance,
- long-term trust in automation.
