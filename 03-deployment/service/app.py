### Operational Considerations
# This service illustrates a basic online inference pattern.
#
# In real systems, additional concerns include:
# - request authentication
# - rate limiting
# - logging and tracing
# - model versioning
# - error handling and fallbacks
#
# These aspects will be addressed in later modules.

#--------------------------------------------

## IMPORTS
# FastAPI provides a lightweight, high-performance framework for APIs
from fastapi import FastAPI

# Pydantic is used for input validation and schema definition
from pydantic import BaseModel

# joblib is used to load the serialized ML model
import joblib

# NumPy is required to prepare input data for the model
import numpy as np


## MODEL LOADING
# Load the trained model at application startup
# This avoids reloading the model on every request
# which reduces inference latency, avoids unnecessary I/O, ensures predictable performance.
# In production systems, model loading failures should be treated as fatal startup errors.
model = joblib.load("model.joblib")


## FASTAPI APP INITIALIZATION
# Initialize the FastAPI application
app = FastAPI(
    title="ML Inference Service",
    description="Simple synchronous inference API",
    version="1.0"
)


## REQUEST/RESPONSE SCHEMAS
# Define the input data schema
class PredictionRequest(BaseModel):
    """
    Input schema for prediction requests.

    The client must provide a list of numerical features
    in the same order used during training.
    """
    features: list[float]


# Prediction Endpoint
@app.post("/predict")
def predict(request: PredictionRequest):
    """
    Perform synchronous inference on a single input instance.

    This endpoint is designed for low-latency, real-time use cases.
    """

    # Convert input list into a NumPy array
    # Reshape is required because scikit-learn expects 2D inputs
    X = np.array(request.features).reshape(1, -1)

    # Generate class prediction
    prediction = model.predict(X)[0]

    # Generate probability estimate
    probability = model.predict_proba(X)[0, 1]

    # Return a structured JSON response
    return {
        "prediction": int(prediction),
        "probability": float(probability)
    }
