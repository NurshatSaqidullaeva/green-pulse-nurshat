from pathlib import Path
from typing import Optional
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()
model, fill, sparse_threshold = joblib.load(Path(__file__).with_name("alert.joblib"))

class Reading(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)
    TEMP: float
    PRES: float = Field(gt=0)
    DEWP: float
    WSPM: float = Field(ge=0)
    lag_pm: Optional[float] = Field(default=None, ge=0)

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/predict")
def predict(reading: Reading):
    row = reading.model_dump()
    missing = reading.lag_pm is None
    if missing:
        row["lag_pm"] = fill
    probability = float(model.predict_proba(pd.DataFrame([row]))[0,1])
    threshold = sparse_threshold if missing else .5
    return {"alert":probability >= threshold,"probability":probability,"lag_missing":missing}
