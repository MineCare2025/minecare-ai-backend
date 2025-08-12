from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

# Load the trained model
with open("models/failure_predictor.pkl", "rb") as f:
    model = pickle.load(f)

class SensorData(BaseModel):
    temperature: float
    vibration: float
    pressure: float

@app.post("/predict-failure")
def predict_failure(data: SensorData):
    features = np.array([[data.temperature, data.vibration, data.pressure]])
    prediction = model.predict(features)[0]
    return {"failure_predicted": bool(prediction)}
