
from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = PROJECT_ROOT / "data" / "processed" / "sms_cleaned.csv"
FEATURE_DIR = PROJECT_ROOT / "data" / "features"
MODEL_DIR = PROJECT_ROOT / "models"

def load_data():
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_PATH}")

    return pd.read_csv(INPUT_PATH)


def create_features(df):

    X = df["message"]
    y = df["label"].map({"ham": 0, "spam": 1})

    if y.isnull().any():
        raise ValueError("Unexpected labels found.")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.95
    )

    # Learn vocabulary using training data only
    X_train_tfidf = vectorizer.fit_transform(X_train)

    # Apply the learned vocabulary to test data
    X_test_tfidf = vectorizer.transform(X_test)

    return (
        X_train_tfidf,
        X_test_tfidf,
        y_train,
        y_test,
        vectorizer
    )


def save_features(X_train, X_test, y_train, y_test, vectorizer):

    FEATURE_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(X_train, FEATURE_DIR / "X_train.pkl")
    joblib.dump(X_test, FEATURE_DIR / "X_test.pkl")
    joblib.dump(y_train, FEATURE_DIR / "y_train.pkl")
    joblib.dump(y_test, FEATURE_DIR / "y_test.pkl")

    joblib.dump(vectorizer, MODEL_DIR / "tfidf_vectorizer.pkl")

    print("Feature files saved successfully.")


def main():

    print("========== TF-IDF FEATURE ENGINEERING ==========")

    df = load_data()

    print("Dataset shape:", df.shape)

    X_train, X_test, y_train, y_test, vectorizer = create_features(df)

    print("\nTraining feature shape:", X_train.shape)
    print("Testing feature shape:", X_test.shape)

    print("\nTraining records:", len(y_train))
    print("Testing records:", len(y_test))

    print("\nNumber of vocabulary features:", len(vectorizer.vocabulary_))

    print("\nTraining label distribution:")
    print(y_train.value_counts())

    print("\nTesting label distribution:")
    print(y_test.value_counts())

    save_features(X_train, X_test, y_train, y_test, vectorizer)

    print("\nFeature engineering completed successfully!")


if __name__ == "__main__":
    main()
