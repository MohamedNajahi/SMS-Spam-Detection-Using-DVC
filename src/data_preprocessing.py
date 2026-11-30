
from pathlib import Path
import pandas as pd
import re

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Input and output paths
INPUT_PATH = PROJECT_ROOT / "data" / "raw" / "sms.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "sms_cleaned.csv"


def load_data(path: Path) -> pd.DataFrame:
    """Load the raw SMS dataset."""

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    df = pd.read_csv(path)

    print("Raw dataset loaded successfully.")
    return df


def validate_data(df: pd.DataFrame) -> None:
    """Validate the dataset."""

    required_columns = {"label", "message"}

    if not required_columns.issubset(df.columns):
        raise ValueError("Required columns are missing.")

    if df.empty:
        raise ValueError("Dataset is empty.")

    if df["label"].isnull().any():
        raise ValueError("Missing labels found.")

    if df["message"].isnull().any():
        raise ValueError("Missing messages found.")

    invalid_labels = set(df["label"].unique()) - {"ham", "spam"}

    if invalid_labels:
        raise ValueError(f"Invalid labels: {invalid_labels}")


def clean_text(message: str) -> str:
    """Clean individual SMS messages."""

    # Convert text to lowercase
    message = message.lower()

    # Replace URLs with a special token
    message = re.sub(
        r"https?://\S+|www\.\S+",
        " URLTOKEN ",
        message
    )

    # Replace email addresses with a special token
    message = re.sub(
        r"\S+@\S+\.\S+",
        " EMAILTOKEN ",
        message
    )

    # Remove extra whitespace
    message = re.sub(r"\s+", " ", message)

    return message.strip()


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """Preprocess the complete dataset."""

    print("\nStarting preprocessing...")

    # Work on a copy of the original data
    df = df.copy()

    # Remove rows containing missing values
    df = df.dropna(subset=["label", "message"])

    # Standardise labels
    df["label"] = df["label"].str.strip().str.lower()

    # Remove exact duplicate records
    before = len(df)
    df = df.drop_duplicates(subset=["label", "message"])
    removed = before - len(df)

    print(f"Duplicate records removed: {removed}")

    # Clean message text
    df["message"] = df["message"].astype(str).apply(clean_text)

    # Remove empty messages
    df = df[df["message"].str.strip() != ""]

    # Reset row numbering
    df = df.reset_index(drop=True)

    return df


def save_data(df: pd.DataFrame, path: Path) -> None:
    """Save the processed dataset."""

    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False, encoding="utf-8")

    print(f"\nProcessed dataset saved to: {path}")


def main():

    print("========== SMS DATA PREPROCESSING ==========")

    df = load_data(INPUT_PATH)

    validate_data(df)

    print("\nBefore preprocessing:")
    print("Dataset shape:", df.shape)

    processed_df = preprocess_data(df)

    print("\nAfter preprocessing:")
    print("Dataset shape:", processed_df.shape)

    print("\nLabel distribution:")
    print(processed_df["label"].value_counts())

    print("\nSample cleaned messages:")
    print(processed_df.head())

    save_data(processed_df, OUTPUT_PATH)

    print("\nPreprocessing completed successfully!")


if __name__ == "__main__":
    main()
