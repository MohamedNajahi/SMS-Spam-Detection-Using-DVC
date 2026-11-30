
from pathlib import Path
import joblib

from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FEATURE_DIR = PROJECT_ROOT / "data" / "features"
MODEL_DIR = PROJECT_ROOT / "models"


def load_features():

    X_train = joblib.load(FEATURE_DIR / "X_train.pkl")
    y_train = joblib.load(FEATURE_DIR / "y_train.pkl")

    return X_train, y_train


def train_models(X_train, y_train):

    models = {
        "naive_bayes": MultinomialNB(),
        "logistic_regression": LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    }

    trained_models = {}

    for name, model in models.items():

        print(f"\nTraining {name}...")

        model.fit(X_train, y_train)

        trained_models[name] = model

        print(f"{name} training completed.")

    return trained_models


def save_models(trained_models):

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    for name, model in trained_models.items():

        output_path = MODEL_DIR / f"{name}.pkl"

        joblib.dump(model, output_path)

        print(f"Saved: {output_path}")


def main():

    print("========== MODEL TRAINING ==========")

    X_train, y_train = load_features()

    print("Training records:", X_train.shape[0])
    print("Number of features:", X_train.shape[1])

    trained_models = train_models(X_train, y_train)

    save_models(trained_models)

    print("\nModel training completed successfully!")


if __name__ == "__main__":
    main()
