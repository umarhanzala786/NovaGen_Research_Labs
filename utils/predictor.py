import joblib
import pandas as pd

# Load Model
model = joblib.load("health_prediction_model.pkl")


def predict_health(input_df):
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0]

    confidence = float(max(probability) * 100)

    return prediction, confidence

