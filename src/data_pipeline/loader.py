"""
Loads all rainfall CSV files from the raw data directory.
"""

import pandas as pd

from src.config import RAW_RAINFALL


def get_rainfall_files():
    """
    Returns a sorted list of rainfall CSV files.
    """

    csv_files = sorted(RAW_RAINFALL.glob("*.csv"))

    if len(csv_files) == 0:
        raise FileNotFoundError(
            f"No CSV files found in {RAW_RAINFALL}"
        )

    return csv_files


def load_single_file(file_path):
    """
    Load a single rainfall CSV.
    """

    print(f"\nReading : {file_path.name}")

    df = pd.read_csv(file_path)

    print(f"Rows    : {len(df):,}")
    print(f"Columns : {df.shape[1]}")

    return df


def load_all_files():
    """
    Load all rainfall CSV files.
    """

    csv_files = get_rainfall_files()

    dataframes = []

    print("=" * 60)
    print("Loading Rainfall Data")
    print("=" * 60)

    for file in csv_files:

        df = load_single_file(file)

        dataframes.append(df)

    print("\nSuccessfully Loaded", len(dataframes), "datasets")

    return dataframes