"""
Creates monthly rainfall dataset from daily rainfall observations.
"""

import calendar
import numpy as np
import pandas as pd


# ---------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------

def max_consecutive_rainy_days(rainfall):
    """
    Maximum consecutive days with rainfall > 0 mm
    """
    streak = 0
    max_streak = 0

    for value in rainfall:
        if value > 0:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 0

    return max_streak


def max_n_day_rainfall(rainfall, window):
    """
    Maximum rainfall accumulated over N consecutive days.
    """

    rainfall = np.asarray(rainfall, dtype=float)

    if len(rainfall) < window:
        return rainfall.sum()

    return np.convolve(
        rainfall,
        np.ones(window),
        mode="valid"
    ).max()


# ---------------------------------------------------------
# Main Aggregation Function
# ---------------------------------------------------------

def create_monthly_dataset(df):

    print("=" * 60)
    print("Creating Monthly Dataset")
    print("=" * 60)

    # =====================================================
    # Monthly Statistics
    # =====================================================

    monthly = (
        df.groupby(
            [
                "location_id",
                "district",
                "mandal",
                "observation_location",
                "latitude",
                "longitude",
                "year",
                "month",
            ],
            observed=True,
        )
        .agg(
            monthly_total_rainfall=("rainfall_mm", "sum"),
            monthly_avg_rainfall=("rainfall_mm", "mean"),
            monthly_max_rainfall=("rainfall_mm", "max"),
            monthly_min_rainfall=("rainfall_mm", "min"),
            monthly_median_rainfall=("rainfall_mm", "median"),
            monthly_std_rainfall=("rainfall_mm", "std"),
            rainfall_variance=("rainfall_mm", "var"),
        )
        .reset_index()
    )

    monthly["monthly_std_rainfall"] = (
        monthly["monthly_std_rainfall"]
        .fillna(0)
    )

    monthly["rainfall_variance"] = (
        monthly["rainfall_variance"]
        .fillna(0)
    )

    # =====================================================
    # Rain Event Features
    # =====================================================

    rain_features = (
        df.groupby(
            [
                "location_id",
                "year",
                "month",
            ],
            observed=True,
        )
        .apply(
            lambda x: pd.Series(
                {
                    "rainy_days":
                        (x["rainfall_mm"] > 0).sum(),

                    "heavy_rain_days":
                        (x["rainfall_mm"] >= 64.5).sum(),

                    "very_heavy_days":
                        (x["rainfall_mm"] >= 115.6).sum(),

                    "extreme_days":
                        (x["rainfall_mm"] >= 204.5).sum(),

                    "max_consecutive_rainy_days":
                        max_consecutive_rainy_days(
                            x["rainfall_mm"].values
                        ),

                    "max_3_day_rainfall":
                        max_n_day_rainfall(
                            x["rainfall_mm"].values,
                            3,
                        ),

                    "max_5_day_rainfall":
                        max_n_day_rainfall(
                            x["rainfall_mm"].values,
                            5,
                        ),
                }
            )
        )
        .reset_index()
    )

    # =====================================================
    # Merge
    # =====================================================

    monthly = monthly.merge(
        rain_features,
        on=[
            "location_id",
            "year",
            "month",
        ],
        how="left",
    )

    # =====================================================
    # Derived Features
    # =====================================================

    monthly["days_in_month"] = monthly.apply(
        lambda x: calendar.monthrange(
            int(x["year"]),
            int(x["month"]),
        )[1],
        axis=1,
    )

    monthly["wet_day_ratio"] = (
        monthly["rainy_days"] /
        monthly["days_in_month"]
    )

    monthly["rainfall_intensity"] = (
        monthly["monthly_total_rainfall"] /
        monthly["rainy_days"].replace(0, np.nan)
    ).fillna(0)

    monthly["coefficient_of_variation"] = (
        monthly["monthly_std_rainfall"] /
        monthly["monthly_avg_rainfall"].replace(0, np.nan)
    ).fillna(0)

    # =====================================================
    # Column Order
    # =====================================================

    monthly = monthly[
        [
            "location_id",
            "district",
            "mandal",
            "observation_location",
            "latitude",
            "longitude",
            "year",
            "month",

            "monthly_total_rainfall",
            "monthly_avg_rainfall",
            "monthly_max_rainfall",
            "monthly_min_rainfall",
            "monthly_median_rainfall",
            "monthly_std_rainfall",
            "rainfall_variance",

            "rainy_days",
            "heavy_rain_days",
            "very_heavy_days",
            "extreme_days",

            "max_consecutive_rainy_days",
            "max_3_day_rainfall",
            "max_5_day_rainfall",

            "days_in_month",
            "wet_day_ratio",
            "rainfall_intensity",
            "coefficient_of_variation",
        ]
    ]

    print("\nMonthly Dataset Created Successfully")

    print(f"Shape : {monthly.shape}")

    return monthly