# Module 03 — Deployment Foundations

## Objectives
This module introduces the foundational patterns required to deploy
machine learning models into production environments.

By the end of this module, the learner will be able to:
- Understand common ML serving patterns
- Package a trained model for deployment
- Expose a model via a REST API (FastAPI)
- Reason about latency, reliability, and versioning

---

## Module Structure
```
03-deployment/
├── README.md
├── theory/
│   └── deployment_principles.md
├── notebooks/
│   └── week3_model_packaging.ipynb
├── service/
│   ├── app.py
│   └── Dockerfile
├── requests/
│   └── predict.http
└── exercises/
    └── challenge.md
```
---

## Theory Overview
The theory section covers:
- Why deployment is a system-design problem
- Offline vs online inference
- Model packaging and serialization
- API-based serving patterns
- Failure modes and operational constraints

---

## Business Context
A model only creates value **after deployment**.

Poor deployment decisions lead to:
- high latency and degraded user experience
- unstable systems
- inability to roll back or debug failures

Deployment must therefore be treated as a **first-class engineering discipline**.

---

## Hands-On Components
This module includes:
- a notebook for model packaging
- a minimal FastAPI service
- a Dockerfile for reproducible deployment

The example builds on the models developed in Weeks 1–2.

---

## Expected Outputs
- A packaged ML model
- A REST API for inference
- A containerized deployment artifact

---

## References
- FastAPI documentation
- Docker best practices
- Google ML deployment patterns

---

## How to Use the Code

This module is designed to be followed sequentially.

1. **Model Packaging**  
   Start with the notebook in `notebooks/week3_model_packaging.ipynb`.  
   Run all cells to train a simple model and serialize it as `model.joblib`.
   This step simulates the offline training phase of an ML system.

2. **Service Execution**  
   The serialized model is consumed by the FastAPI service in `service/app.py`.  
   This file defines a minimal REST API for synchronous inference (packed in the Docker container).

3. **Containerized Deployment**  
   Use the provided `Dockerfile` to build a container image that packages:
   - the inference service,
   - the trained model,
   - and all required dependencies.

   The resulting container represents a reproducible deployment artifact.

4. **Inference**  
   Once the service is running, predictions can be obtained by sending
   HTTP POST requests to the `/predict` endpoint with a JSON payload
   containing the input features.

### Quick Inference from VS Code

There is a sample HTTP request in `requests/predict.http`.

Using the VS Code *REST Client* extension, you can:
- send HTTP requests directly from the editor (in predict.http file),
- inspect responses inline,
- test the inference API without external tools.


