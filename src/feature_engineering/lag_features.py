"""
Creates lag features.
"""

LAG_COLUMNS = [
    "monthly_total_rainfall",
    "monthly_avg_rainfall",
    "rainy_days",
]


def create_lag_features(df):

    print("=" * 60)
    print("Creating Lag Features")
    print("=" * 60)

    df = df.sort_values(
        ["location_id", "year", "month"]
    )

    for column in LAG_COLUMNS:

        for lag in [1, 2, 3, 6, 12]:

            df[f"{column}_lag_{lag}"] = (
                df.groupby("location_id")[column]
                  .shift(lag)
            )

    print("✓ Lag Features Created")

    return df