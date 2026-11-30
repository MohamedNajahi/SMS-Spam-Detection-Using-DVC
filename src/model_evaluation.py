
from pathlib import Path
import joblib
import json

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FEATURE_DIR = PROJECT_ROOT / "data" / "features"
MODEL_DIR = PROJECT_ROOT / "models"
REPORT_DIR = PROJECT_ROOT / "reports"


def load_test_data():

    X_test = joblib.load(FEATURE_DIR / "X_test.pkl")
    y_test = joblib.load(FEATURE_DIR / "y_test.pkl")

    return X_test, y_test


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "f1_score": f1_score(
            y_test, predictions, zero_division=0
        ),
        "roc_auc": roc_auc_score(y_test, probabilities),
        "confusion_matrix": confusion_matrix(
            y_test, predictions
        ).tolist()
    }

    return metrics


def main():

    print("========== MODEL EVALUATION ==========")

    X_test, y_test = load_test_data()

    results = {}

    model_names = [
        "naive_bayes",
        "logistic_regression"
    ]

    for name in model_names:

        model_path = MODEL_DIR / f"{name}.pkl"

        model = joblib.load(model_path)

        print(f"\nEvaluating {name}...")

        metrics = evaluate_model(model, X_test, y_test)

        results[name] = metrics

        print("\nClassification report:")
        print(
            classification_report(
                y_test,
                model.predict(X_test),
                target_names=["ham", "spam"],
                zero_division=0
            )
        )

        print("Metrics:")
        for metric, value in metrics.items():
            print(f"{metric}: {value}")

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_path = REPORT_DIR / "evaluation.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"\nEvaluation report saved: {report_path}")

    print("\nEvaluation completed successfully!")


if __name__ == "__main__":
    main()
