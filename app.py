# from fastapi import FastAPI
# from pydantic import BaseModel
#
# app = FastAPI()
#
#
# class PredictionInput(BaseModel):
#     value: float
#
#
# @app.get("/health")
# def health():
#     return {
#         "status": "ok"
#     }
#
#
# @app.post("/predict")
# def predict(data: PredictionInput):
#     prediction = data.value * 2
#
#     return {
#         "input": data.value,
#         "prediction": prediction
#     }


# from fastapi import FastAPI
# from pydantic import BaseModel
#
# app = FastAPI()
#
# APP_VERSION = "2.0"
#
#
# class PredictionInput(BaseModel):
#     value: float
#
#
# @app.get("/health")
# def health():
#     return {
#         "status": "ok",
#         "version": APP_VERSION
#     }
#
#
# @app.post("/predict")
# def predict(data: PredictionInput):
#     prediction = data.value * 3
#
#     return {
#         "input": data.value,
#         "prediction": prediction,
#         "version": APP_VERSION
#     }


import os

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

APP_VERSION = os.getenv("APP_VERSION", "3.0")
PREDICTION_MULTIPLIER = float(os.getenv("PREDICTION_MULTIPLIER", "2"))


class PredictionInput(BaseModel):
    value: float


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": APP_VERSION
    }


@app.post("/predict")
def predict(data: PredictionInput):
    prediction = data.value * PREDICTION_MULTIPLIER

    return {
        "input": data.value,
        "prediction": prediction,
        "multiplier": PREDICTION_MULTIPLIER,
        "version": APP_VERSION
    }