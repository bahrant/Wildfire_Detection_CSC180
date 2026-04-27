"""Evaluation helpers for the wildfire risk model."""

from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from .config import RISK_LABELS


def evaluate_model(model, X_test, y_test):
    """Evaluate the model and return readable metrics."""
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    report = classification_report(
        y_test,
        predictions,
        target_names=[RISK_LABELS[i] for i in sorted(RISK_LABELS)],
        zero_division=0,
    )
    matrix = confusion_matrix(y_test, predictions)

    return {
        "accuracy": accuracy,
        "classification_report": report,
        "confusion_matrix": matrix,
    }


def save_evaluation_report(metrics, report_path):
    """Save model accuracy, classification report, and confusion matrix."""
    path = Path(report_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        file.write("Wildfire Risk Model Evaluation Report\n")
        file.write("=====================================\n\n")
        file.write(f"Accuracy: {metrics['accuracy']:.4f}\n\n")
        file.write("Classification Report:\n")
        file.write(metrics["classification_report"])
        file.write("\nConfusion Matrix:\n")
        file.write(str(metrics["confusion_matrix"]))
        file.write("\n")


def save_feature_importance_plot(model, plot_path):
    """Save a feature importance plot for the Random Forest model."""
    path = Path(plot_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    classifier = model.named_steps["classifier"]
    importances = classifier.feature_importances_
    feature_names = model.named_steps["preprocessor"].named_steps["transform"].get_feature_names_out()

    pairs = sorted(zip(feature_names, importances), key=lambda item: item[1], reverse=True)[:15]
    labels = [item[0].replace("numeric__", "").replace("categorical__", "") for item in pairs]
    values = [item[1] for item in pairs]

    plt.figure(figsize=(10, 6))
    plt.barh(labels[::-1], values[::-1])
    plt.xlabel("Importance")
    plt.title("Top 15 Wildfire Risk Feature Importances")
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
