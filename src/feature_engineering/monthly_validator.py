"""
Validates monthly rainfall dataset.
"""

import pandas as pd


def validate_monthly_dataset(df: pd.DataFrame):

    print("\n" + "=" * 60)
    print("MONTHLY DATA VALIDATION")
    print("=" * 60)

    print(f"Rows                : {len(df):,}")
    print(f"Columns             : {df.shape[1]}")
    print(f"Unique Locations    : {df['location_id'].nunique()}")
    print(f"Year Range          : {df['year'].min()} - {df['year'].max()}")

    print("\nMonths")
    print(sorted(df["month"].unique()))

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nDuplicate Rows")
    print(df.duplicated().sum())

    print("\nRainfall Statistics")
    print(df["monthly_total_rainfall"].describe())