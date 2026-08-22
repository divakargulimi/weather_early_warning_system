"""
Creates the monthly rainfall dataset.
"""

from pathlib import Path
import pandas as pd

from src.feature_engineering.monthly_aggregator import create_monthly_dataset
from src.feature_engineering.monthly_validator import validate_monthly_dataset


INPUT = Path("data/processed/rainfall_master.parquet")
OUTPUT = Path("data/processed/rainfall_monthly.parquet")


def run_monthly_pipeline():

    print("=" * 60)
    print("MONTHLY PIPELINE")
    print("=" * 60)

    df = pd.read_parquet(INPUT)

    print(f"\nLoaded Daily Dataset : {df.shape}")

    monthly = create_monthly_dataset(df)

    validate_monthly_dataset(monthly)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    monthly.to_parquet(
        OUTPUT,
        index=False,
    )

    print(f"\nSaved : {OUTPUT}")

    print("\nMONTHLY PIPELINE COMPLETED")

    return monthly


if __name__ == "__main__":

    run_monthly_pipeline()