# Deployment Principles for ML Systems

## 1. Deployment Is a System Problem
Deployment involves more than exposing a model:
- latency constraints
- fault tolerance
- versioning
- observability

Architectural decisions at this stage directly affect system reliability.

---

## 2. Serving Patterns
Common patterns include:
- Batch inference (offline jobs)
- Online synchronous APIs
- Streaming inference

Each pattern has different trade-offs in cost, latency, and complexity.

---

## 3. Model Packaging
Models must be:
- serializable
- versioned
- reproducible

Common formats:
- Pickle (simple, Python-specific)
- Joblib
- ONNX (portable, cross-platform)

---

## 4. API-Based Serving
REST APIs are commonly used because they:
- decouple model logic from clients
- enable scaling and monitoring
- support versioning strategies

---

## 5. Business Implications
From a business perspective:
- slow inference affects user satisfaction
- unstable services increase operational cost
- lack of versioning prevents safe iteration

Deployment quality directly impacts business trust.
