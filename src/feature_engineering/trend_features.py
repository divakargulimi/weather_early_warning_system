"""
Creates rainfall trend features.
"""

import numpy as np
import pandas as pd


TARGET_COLUMN = "monthly_total_rainfall"


def create_trend_features(df: pd.DataFrame):

    print("=" * 60)
    print("Creating Trend Features")
    print("=" * 60)

    df = df.sort_values(
        ["location_id", "year", "month"]
    )

    grouped = df.groupby("location_id")

    # -------------------------------------------------
    # Monthly Difference
    # -------------------------------------------------

    df["rainfall_diff"] = (
        grouped[TARGET_COLUMN]
        .diff()
    )

    # -------------------------------------------------
    # Percentage Change
    # -------------------------------------------------

    df["rainfall_pct_change"] = (
        grouped[TARGET_COLUMN]
        .pct_change()
        .replace([np.inf, -np.inf], np.nan)
    )

    # -------------------------------------------------
    # Cumulative Rainfall
    # -------------------------------------------------

    df["cumulative_rainfall"] = (
        grouped[TARGET_COLUMN]
        .cumsum()
    )

    # -------------------------------------------------
    # Expanding Mean
    # -------------------------------------------------

    df["expanding_mean_rainfall"] = (
        grouped[TARGET_COLUMN]
        .transform(
            lambda x: x.shift(1).expanding().mean()
        )
    )

    # -------------------------------------------------
    # Expanding Maximum
    # -------------------------------------------------

    df["historical_max_rainfall"] = (
        grouped[TARGET_COLUMN]
        .transform(
            lambda x: x.shift(1).expanding().max()
        )
    )

    # -------------------------------------------------
    # Rainfall Anomaly
    # -------------------------------------------------

    df["rainfall_anomaly"] = (
        df[TARGET_COLUMN] -
        df["expanding_mean_rainfall"]
    )

    # -------------------------------------------------
    # Z-Score Anomaly
    # -------------------------------------------------

    expanding_std = (
        grouped[TARGET_COLUMN]
        .transform(
            lambda x: x.shift(1).expanding().std()
        )
    )

    df["rainfall_zscore"] = (
        (
            df[TARGET_COLUMN] -
            df["expanding_mean_rainfall"]
        )
        /
        expanding_std.replace(0, np.nan)
    )

    print("✓ Trend Features Created")

    return df