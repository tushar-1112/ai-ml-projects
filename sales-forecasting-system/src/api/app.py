from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd, io, os
from src.models.forecast import simple_forecast

app = FastAPI(title="Sales Forecasting System")

class DataPayload(BaseModel):
    csv: str  # CSV content as string

@app.post("/forecast/")
async def forecast(payload: DataPayload):
    # Accept CSV string and produce a naive forecast
    df = pd.read_csv(io.StringIO(payload.csv))
    # Expect df to have 'ds' and 'y' columns (prophet style) else try to infer
    result = simple_forecast(df)
    return result
