"""
Creates calendar and seasonal features.
"""

import numpy as np


def add_time_features(df):
    """
    Add time-based features.
    """

    print("=" * 60)
    print("Creating Time Features")
    print("=" * 60)

    # -------------------------
    # Quarter
    # -------------------------

    df["quarter"] = (
        ((df["month"] - 1) // 3) + 1
    ).astype("int8")

    # -------------------------
    # Season
    # -------------------------

    season_map = {
        1: "Winter",
        2: "Winter",
        3: "Summer",
        4: "Summer",
        5: "Summer",
        6: "Monsoon",
        7: "Monsoon",
        8: "Monsoon",
        9: "Monsoon",
        10: "Post_Monsoon",
        11: "Post_Monsoon",
        12: "Winter",
    }

    df["season"] = (
        df["month"]
        .map(season_map)
        .astype("category")
    )

    # -------------------------
    # Monsoon Indicator
    # -------------------------

    df["is_monsoon"] = (
        df["month"]
        .isin([6, 7, 8, 9])
        .astype("int8")
    )

    # -------------------------
    # Month Cyclic Encoding
    # -------------------------

    df["month_sin"] = np.sin(
        2 * np.pi * df["month"] / 12
    )

    df["month_cos"] = np.cos(
        2 * np.pi * df["month"] / 12
    )

    print("✓ Time Features Created")

    return df