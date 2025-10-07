from fastapi import FastAPI
from pydantic import BaseModel
import joblib, os, numpy as np

app = FastAPI(title='Credit Risk API')
model_path = 'models/model.joblib'
MODEL = None
if os.path.exists(model_path):
    MODEL = joblib.load(model_path)

class Applicant(BaseModel):
    features: list

@app.post('/predict/')
async def predict(a: Applicant):
    if MODEL is None:
        return {'error': 'Model artifact not found. Train the model first.'}
    x = np.array(a.features).reshape(1, -1)
    pred = MODEL.predict(x).tolist()
    return {'prediction': pred[0]}
