"""
Prepare final dataset for Machine Learning.
"""

import pandas as pd
from sklearn.preprocessing import LabelEncoder

TARGET = "target_next_month_rainfall"

DROP_COLUMNS = [

    "location_id",

    "district",
    "mandal",
    "observation_location",

    "latitude",
    "longitude",

    "target_rainfall_category",

    "canal_name",
    "nearest_embankment",
    "nearest_river"
]


def prepare_features(df):

    print("=" * 70)
    print("FEATURE PREPARATION")
    print("=" * 70)

    # ----------------------------------------------------
    # Remove rows without target
    # ----------------------------------------------------

    df = df.dropna(subset=[TARGET]).copy()

    print(f"Rows Remaining : {len(df):,}")

    # ----------------------------------------------------
    # Separate X and y
    # ----------------------------------------------------

    X = df.drop(columns=DROP_COLUMNS + [TARGET])

    y = df[TARGET]

    # ----------------------------------------------------
    # Encode categorical columns
    # ----------------------------------------------------

    encoders = {}

    categorical_cols = X.select_dtypes(
        include=["object", "category"]
    ).columns

    print("\nEncoding Columns")

    for col in categorical_cols:

        le = LabelEncoder()

        X[col] = le.fit_transform(
            X[col].astype(str)
        )

        encoders[col] = le

        print(f"✓ {col}")

    print(f"\nFinal Features : {X.shape[1]}")

    return X, y, encoders