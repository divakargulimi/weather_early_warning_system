"""
Cleans and standardizes rainfall datasets.
"""

import pandas as pd


def rename_columns(df):
    """
    Rename columns to project standard names.
    """

    column_mapping = {
        "village": "observation_location",
        "centroid_lat": "latitude",
        "centroid_lon": "longitude",
    }

    return df.rename(columns=column_mapping)


def remove_missing_rainfall(df):
    """
    Remove rows where rainfall is missing.
    """

    before = len(df)

    df = df.dropna(subset=["rainfall_mm"]).copy()

    removed = before - len(df)

    print(f"Removed {removed:,} rows with missing rainfall.")

    return df


def convert_datatypes(df):
    """
    Convert columns to efficient datatypes.
    """

    df["date"] = pd.to_datetime(df["date"])

    df["rainfall_mm"] = df["rainfall_mm"].astype("float32")

    df["latitude"] = df["latitude"].astype("float32")
    df["longitude"] = df["longitude"].astype("float32")

    categorical_cols = [
        "district",
        "mandal",
        "observation_location",
    ]

    for col in categorical_cols:
        df[col] = df[col].astype("category")

    return df


def create_time_features(df):
    """
    Create basic time features.
    """

    df["year"] = df["date"].dt.year.astype("int16")

    df["month"] = df["date"].dt.month.astype("int8")

    df["day"] = df["date"].dt.day.astype("int8")

    df["quarter"] = df["date"].dt.quarter.astype("int8")

    df["day_of_year"] = df["date"].dt.dayofyear.astype("int16")

    return df


def create_location_id(df):
    """
    Create unique rainfall observation location ID.
    """

    df["location_id"] = (
        df["district"].astype(str)
        + "_"
        + df["mandal"].astype(str)
        + "_"
        + df["observation_location"].astype(str)
        + "_"
        + df["latitude"].round(6).astype(str)
        + "_"
        + df["longitude"].round(6).astype(str)
    )

    df["location_id"] = df["location_id"].astype("category")

    return df


def sort_dataset(df):
    """
    Sort for time-series processing.
    """

    return df.sort_values(
        ["location_id", "date"]
    ).reset_index(drop=True)


def clean_dataset(df):
    """
    Complete cleaning pipeline.
    """

    print("=" * 60)
    print("Cleaning Dataset")
    print("=" * 60)

    df = rename_columns(df)

    df = remove_missing_rainfall(df)

    df = convert_datatypes(df)

    df = create_time_features(df)

    df = create_location_id(df)

    df = sort_dataset(df)

    print("Cleaning completed successfully.")

    return df