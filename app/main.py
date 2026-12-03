"""API Iris : prédit l'espèce d'une fleur à partir de ses 4 mesures (en cm)."""
import os
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_PATH = Path(os.getenv("MODEL_PATH", "model/iris.joblib"))
app = FastAPI(title="API Iris", version=os.getenv("APP_VERSION", "dev"))
_model = None


def get_model() -> dict:
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


class Fleur(BaseModel):
    sepal_length: float = Field(gt=0, description="Longueur du sépale (cm)")
    sepal_width: float = Field(gt=0, description="Largeur du sépale (cm)")
    petal_length: float = Field(gt=0, description="Longueur du pétale (cm)")
    petal_width: float = Field(gt=0, description="Largeur du pétale (cm)")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "modele": MODEL_PATH.name}


@app.post("/predict")
def predict(fleur: Fleur) -> dict:
    bundle = get_model()
    x = [[fleur.sepal_length, fleur.sepal_width, fleur.petal_length, fleur.petal_width]]
    proba = bundle["model"].predict_proba(x)[0]
    i = int(proba.argmax())
    return {"espece": bundle["classes"][i], "probabilite": round(float(proba[i]), 3)}
