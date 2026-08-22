"""
Validates the final ML feature dataset.
"""

import pandas as pd


def validate_features(df: pd.DataFrame):

    print("\n" + "=" * 70)
    print("FEATURE VALIDATION")
    print("=" * 70)

    print(f"Dataset Shape      : {df.shape}")

    print(f"Duplicate Rows     : {df.duplicated().sum()}")

    print(f"Unique Locations   : {df['location_id'].nunique()}")

    print(f"Year Range         : {df['year'].min()} - {df['year'].max()}")

    print("\nMissing Values")

    missing = (
        df.isnull()
        .sum()
        .sort_values(ascending=False)
    )

    print(missing[missing > 0])

    print("\nData Types")

    print(df.dtypes)

    print("\nTarget Statistics")

    print(df["target_next_month_rainfall"].describe())

    print("\nFeature Validation Completed")