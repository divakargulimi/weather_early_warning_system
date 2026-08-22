"""
Creates rolling window features.
"""

import pandas as pd


ROLLING_COLUMN = "monthly_total_rainfall"


def create_rolling_features(df: pd.DataFrame):

    print("=" * 60)
    print("Creating Rolling Features")
    print("=" * 60)

    df = df.sort_values(
        ["location_id", "year", "month"]
    )

    grouped = df.groupby("location_id")

    # -------------------------
    # 3 Month Rolling
    # -------------------------

    df["rolling_3_mean"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(3).mean()
        )
    )

    df["rolling_3_sum"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(3).sum()
        )
    )

    df["rolling_3_max"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(3).max()
        )
    )

    df["rolling_3_std"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(3).std()
        )
    )

    # -------------------------
    # 6 Month Rolling
    # -------------------------

    df["rolling_6_mean"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(6).mean()
        )
    )

    df["rolling_6_sum"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(6).sum()
        )
    )

    df["rolling_6_max"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(6).max()
        )
    )

    # -------------------------
    # 12 Month Rolling
    # -------------------------

    df["rolling_12_mean"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(12).mean()
        )
    )

    df["rolling_12_sum"] = (
        grouped[ROLLING_COLUMN]
        .transform(
            lambda x: x.shift(1).rolling(12).sum()
        )
    )

    print("✓ Rolling Features Created")

    return df