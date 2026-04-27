"""Data loading utilities for the wildfire risk project."""

from pathlib import Path
import pandas as pd

from .config import TARGET_COLUMN, NUMERIC_FEATURES, CATEGORICAL_FEATURES


def load_wildfire_data(csv_path):
    """Load wildfire data from a CSV file and validate required columns."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    data = pd.read_csv(path)
    required = NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TARGET_COLUMN]
    missing = [col for col in required if col not in data.columns]
    if missing:
        raise ValueError(
            "The dataset is missing required columns: " + ", ".join(missing)
        )

    return data


def split_features_and_target(data):
    """Separate input features from the wildfire risk target label."""
    X = data[NUMERIC_FEATURES + CATEGORICAL_FEATURES].copy()
    y = data[TARGET_COLUMN].copy()
    return X, y
