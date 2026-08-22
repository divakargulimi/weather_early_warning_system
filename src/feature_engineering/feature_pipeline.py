"""
Reusable Feature Engineering Pipeline
"""

from pathlib import Path
import pandas as pd

from src.feature_engineering.time_features import add_time_features
from src.feature_engineering.lag_features import create_lag_features
from src.feature_engineering.rolling_features import create_rolling_features
from src.feature_engineering.trend_features import create_trend_features
from src.feature_engineering.target_builder import create_target
from src.feature_engineering.feature_validator import validate_features


INPUT = Path("data/processed/rainfall_monthly.parquet")
OUTPUT = Path("data/processed/ml_dataset.parquet")


# ======================================================
# Reusable Pipeline
# ======================================================

def run_feature_pipeline(df: pd.DataFrame) -> pd.DataFrame:

    df = add_time_features(df)

    df = create_lag_features(df)

    df = create_rolling_features(df)

    df = create_trend_features(df)

    df = create_target(df)

    return df


# ======================================================
# Training Pipeline
# ======================================================

def run_training_pipeline():

    print("=" * 70)
    print("FEATURE ENGINEERING PIPELINE")
    print("=" * 70)

    df = pd.read_parquet(INPUT)

    print(f"Loaded : {df.shape}")

    df = run_feature_pipeline(df)

    validate_features(df)

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        OUTPUT,
        index=False
    )

    print("Saved :", OUTPUT)

    return df


if __name__ == "__main__":

    run_training_pipeline()