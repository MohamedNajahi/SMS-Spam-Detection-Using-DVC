
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "download"
    / "extracted"
    / "SMSSpamCollection"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "sms.csv"
)


# --------------------------------------------------
# 2. Load the original dataset
# --------------------------------------------------

def load_data(data_path: Path) -> pd.DataFrame:
    """
    Load the original SMS dataset.

    The source file is tab-separated and has no header.
    """

    if not data_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {data_path}"
        )

    df = pd.read_csv(
        data_path,
        sep="\t",
        header=None,
        names=["label", "message"],
        encoding="utf-8"
    )

    return df


# --------------------------------------------------
# 3. Validate the dataset
# --------------------------------------------------

def validate_data(df: pd.DataFrame) -> None:

    required_columns = {"label", "message"}

    if not required_columns.issubset(df.columns):
        raise ValueError(
            "Dataset is missing required columns."
        )

    if df.empty:
        raise ValueError("Dataset is empty.")

    invalid_labels = set(df["label"].dropna().unique()) - {
        "ham",
        "spam"
    }

    if invalid_labels:
        raise ValueError(
            f"Unexpected labels found: {invalid_labels}"
        )


# --------------------------------------------------
# 4. Display dataset information
# --------------------------------------------------

def inspect_data(df: pd.DataFrame) -> None:

    print("\n========== DATASET INFORMATION ==========")

    print("\nDataset shape:")
    print(df.shape)

    print("\nFirst five records:")
    print(df.head())

    print("\nColumn information:")
    print(df.info())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nLabel distribution:")
    print(df["label"].value_counts())


# --------------------------------------------------
# 5. Save the raw dataset
# --------------------------------------------------

def save_data(df: pd.DataFrame, output_path: Path) -> None:

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    print(f"\nRaw dataset saved to: {output_path}")


# --------------------------------------------------
# 6. Main function
# --------------------------------------------------

def main():

    print("Starting SMS data ingestion...")

    df = load_data(DATASET_PATH)

    validate_data(df)

    inspect_data(df)

    save_data(df, OUTPUT_PATH)

    print("\nData ingestion completed successfully!")


if __name__ == "__main__":
    main()
