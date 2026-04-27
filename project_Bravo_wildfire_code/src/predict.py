"""Prediction utilities for the wildfire risk model."""

from pathlib import Path
import joblib
import pandas as pd

from .config import DEFAULT_MODEL_PATH, NUMERIC_FEATURES, CATEGORICAL_FEATURES, RISK_LABELS


def load_model(model_path=DEFAULT_MODEL_PATH):
    """Load the saved model pipeline."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {path}. Run python -m src.train first."
        )
    return joblib.load(path)


def predict_single_risk(input_values, model_path=DEFAULT_MODEL_PATH):
    """Predict wildfire risk for one location."""
    model = load_model(model_path)
    columns = NUMERIC_FEATURES + CATEGORICAL_FEATURES
    row = pd.DataFrame([input_values], columns=columns)

    predicted_class = int(model.predict(row)[0])
    probabilities = model.predict_proba(row)[0]

    return {
        "predicted_class": predicted_class,
        "risk_label": RISK_LABELS[predicted_class],
        "probabilities": {
            RISK_LABELS[int(label)]: float(probabilities[index])
            for index, label in enumerate(model.classes_)
        },
    }
