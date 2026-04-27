"""Feature engineering for wildfire risk prediction."""

import numpy as np


def add_engineered_features(df):
    """Add derived wildfire-related features.

    Engineered features:
    - heat_dryness_index: hot and dry conditions increase risk.
    - wind_slope_index: wind and slope can help fire spread.
    - fuel_dryness_index: dry vegetation/fuel risk proxy.
    - aspect_sin/aspect_cos: circular encoding for aspect direction.
    """
    data = df.copy()

    humidity_safe = data["humidity_min"].clip(lower=1)
    data["heat_dryness_index"] = data["temperature_max"] * (100 - humidity_safe) / 100
    data["wind_slope_index"] = data["wind_speed"] * (1 + data["slope"] / 100)
    data["fuel_dryness_index"] = (
        data["days_since_rain"] * 0.45
        + data["days_since_fire"] * 0.02
        + (1 - data["ndvi"].clip(0, 1)) * 25
    )

    radians = np.deg2rad(data["aspect"].fillna(0))
    data["aspect_sin"] = np.sin(radians)
    data["aspect_cos"] = np.cos(radians)

    return data


def engineered_numeric_features(original_numeric_features):
    """Return original numeric columns plus engineered numeric columns."""
    return list(original_numeric_features) + [
        "heat_dryness_index",
        "wind_slope_index",
        "fuel_dryness_index",
        "aspect_sin",
        "aspect_cos",
    ]
