
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib, os
app = FastAPI(title='Predictive Maintenance Model Server')

MODEL_PATH = os.getenv('MODEL_PATH', '/app/model.joblib')

class Input(BaseModel):
    temperature: float
    vibration: float

@app.on_event('startup')
def load_model():
    global model
    if not os.path.exists(MODEL_PATH):
        model = None
    else:
        model = joblib.load(MODEL_PATH)

@app.post('/predict')
def predict(inp: Input):
    if model is None:
        raise HTTPException(status_code=500, detail='Model not found')
    X = [[inp.temperature, inp.vibration]]
    proba = model.predict_proba(X)[0][1]
    return {'failure_probability': float(proba)}
