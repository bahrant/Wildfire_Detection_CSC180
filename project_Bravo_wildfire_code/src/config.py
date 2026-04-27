"""Project configuration values."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

DEFAULT_DATA_PATH = DATA_DIR / "sample_wildfire_data.csv"
DEFAULT_MODEL_PATH = MODEL_DIR / "wildfire_model.joblib"
DEFAULT_REPORT_PATH = OUTPUT_DIR / "evaluation_report.txt"
DEFAULT_PLOT_PATH = OUTPUT_DIR / "feature_importance.png"

TARGET_COLUMN = "wildfire_risk"

NUMERIC_FEATURES = [
    "temperature_max",
    "temperature_avg",
    "humidity_min",
    "wind_speed",
    "precipitation_7day",
    "elevation",
    "slope",
    "aspect",
    "days_since_rain",
    "days_since_fire",
    "canopy_cover",
    "ndvi",
    "population_density",
    "distance_to_road",
]

CATEGORICAL_FEATURES = ["fuel_model_type"]

RISK_LABELS = {
    0: "Low Wildfire Risk",
    1: "Medium Wildfire Risk",
    2: "High Wildfire Risk",
}
