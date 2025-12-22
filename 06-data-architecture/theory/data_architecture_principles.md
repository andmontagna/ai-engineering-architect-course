# Data Architecture Principles for AI Systems

## 1. Data as a First-Class Dependency
Models are replaceable - Data pipelines are not.

AI architecture must prioritize:
- data consistency,
- data quality,
- data availability.

---

## 2. Batch vs Streaming
| Batch                         | Streaming                 |
| ----------------------------- | ------------------------- |
| high throughput               | low latency               |
| historical context            | real-time decisions       |
| retraining and analytics      | operational complexity    |

Based on scenario constraints and requirements, most AI systems use both.

---

## 3. Raw vs Processed Data
Raw data should be:
- immutable
- versioned
- auditable

Processed data:
- optimized for consumption
- derived from raw sources
- reproducible by design

---

## 4. Feature Reuse
Duplicated feature logic leads to:
- inconsistent behavior,
- debugging complexity,
- governance issues.

---

## 5. Business Implications
Good data architecture:
- reduces operational risk,
- accelerates experimentation,
- supports compliance,
- enables scaling AI across teams.