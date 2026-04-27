"""Train the wildfire risk ML model.

Run:
    python -m src.train --data data/sample_wildfire_data.csv
"""

import argparse
from pathlib import Path
import joblib
from sklearn.model_selection import train_test_split, cross_val_score

from .config import DEFAULT_DATA_PATH, DEFAULT_MODEL_PATH, DEFAULT_REPORT_PATH, DEFAULT_PLOT_PATH
from .data_loader import load_wildfire_data, split_features_and_target
from .evaluate import evaluate_model, save_evaluation_report, save_feature_importance_plot
from .model import build_model


def train(data_path=DEFAULT_DATA_PATH, model_path=DEFAULT_MODEL_PATH):
    """Train, evaluate, and save the wildfire risk model."""
    data = load_wildfire_data(data_path)
    X, y = split_features_and_target(data)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    model = build_model(random_state=42)

    # 5-fold cross validation supports the training/validation requirement.
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")

    model.fit(X_train, y_train)
    metrics = evaluate_model(model, X_test, y_test)

    Path(model_path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)

    save_evaluation_report(metrics, DEFAULT_REPORT_PATH)
    save_feature_importance_plot(model, DEFAULT_PLOT_PATH)

    print("Training completed successfully.")
    print(f"Cross-validation accuracy mean: {cv_scores.mean():.4f}")
    print(f"Cross-validation accuracy scores: {cv_scores}")
    print(f"Test accuracy: {metrics['accuracy']:.4f}")
    print(f"Saved model to: {model_path}")
    print(f"Saved evaluation report to: {DEFAULT_REPORT_PATH}")
    print(f"Saved feature importance plot to: {DEFAULT_PLOT_PATH}")

    return model, metrics


def parse_args():
    parser = argparse.ArgumentParser(description="Train wildfire risk model")
    parser.add_argument("--data", default=str(DEFAULT_DATA_PATH), help="Path to training CSV")
    parser.add_argument("--model", default=str(DEFAULT_MODEL_PATH), help="Path to save trained model")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    train(args.data, args.model)
