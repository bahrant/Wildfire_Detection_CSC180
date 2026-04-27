"""Simple command-line wildfire risk application.

Run:
    python -m src.app
"""

from .config import NUMERIC_FEATURES, CATEGORICAL_FEATURES
from .predict import predict_single_risk


def ask_float(prompt, default):
    """Ask user for a float value. Press Enter to use the default."""
    value = input(f"{prompt} [{default}]: ").strip()
    if value == "":
        return float(default)
    return float(value)


def ask_text(prompt, default):
    """Ask user for a text value. Press Enter to use the default."""
    value = input(f"{prompt} [{default}]: ").strip()
    return value if value else default


def collect_user_input():
    """Collect wildfire feature values from the user."""
    print("Enter values for the location you want to check.")
    print("Press Enter to use the default example value.\n")

    defaults = {
        "temperature_max": 96,
        "temperature_avg": 84,
        "humidity_min": 18,
        "wind_speed": 16,
        "precipitation_7day": 0.0,
        "elevation": 450,
        "slope": 22,
        "aspect": 180,
        "days_since_rain": 45,
        "days_since_fire": 1200,
        "canopy_cover": 35,
        "ndvi": 0.28,
        "population_density": 850,
        "distance_to_road": 1.8,
        "fuel_model_type": "chaparral",
    }

    values = {}
    for feature in NUMERIC_FEATURES:
        values[feature] = ask_float(feature, defaults[feature])

    for feature in CATEGORICAL_FEATURES:
        values[feature] = ask_text(feature, defaults[feature])

    return values


def main():
    print("Wildfire Risk Prediction App")
    print("============================\n")
    values = collect_user_input()
    result = predict_single_risk(values)

    print("\nPrediction Result")
    print("-----------------")
    print(f"Risk Level: {result['risk_label']}")
    print("Probabilities:")
    for label, probability in result["probabilities"].items():
        print(f"  {label}: {probability:.3f}")


if __name__ == "__main__":
    main()
