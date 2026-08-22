"""
Creates machine learning target variables.
"""

import numpy as np
import pandas as pd


def rainfall_category(value):
    """
    IMD Daily Rainfall Categories adapted for monthly totals.
    You can refine these thresholds later based on monthly distribution.
    """

    if pd.isna(value):
        return np.nan

    if value < 50:
        return "No/Very Low"

    elif value < 150:
        return "Light"

    elif value < 300:
        return "Moderate"

    elif value < 500:
        return "Heavy"

    else:
        return "Extreme"


def create_target(df):

    print("=" * 60)
    print("Creating Target Variables")
    print("=" * 60)

    df = df.sort_values(
        ["location_id", "year", "month"]
    )

    # ----------------------------------------------------
    # Regression Target
    # ----------------------------------------------------

    df["target_next_month_rainfall"] = (
        df.groupby("location_id")[
            "monthly_total_rainfall"
        ].shift(-1)
    )

    # ----------------------------------------------------
    # Classification Target
    # ----------------------------------------------------

    df["target_rainfall_category"] = (
        df["target_next_month_rainfall"]
        .apply(rainfall_category)
        .astype("category")
    )

    print("✓ Target Variables Created")

    return df