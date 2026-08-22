"""
Validates rainfall datasets before processing.
"""

import pandas as pd


EXPECTED_COLUMNS = {
    "district",
    "mandal",
    "village",
    "date",
    "rainfall_mm",
    "centroid_lat",
    "centroid_lon",
}


def validate_columns(df):
    """
    Validate that all required columns exist.
    Order does not matter.
    """

    actual_columns = set(df.columns)

    missing_columns = EXPECTED_COLUMNS - actual_columns
    extra_columns = actual_columns - EXPECTED_COLUMNS

    if missing_columns:
        raise ValueError(
            f"Missing columns: {sorted(missing_columns)}"
        )

    if extra_columns:
        print(f"Warning: Extra columns found: {sorted(extra_columns)}")

    print("✓ Column validation passed.")


def check_missing_values(df):

    print("\nMissing Values")

    print(df.isnull().sum())


def check_duplicates(df):

    duplicates = df.duplicated().sum()

    print(f"\nDuplicate Rows : {duplicates:,}")


def check_negative_rainfall(df):

    negative = (df["rainfall_mm"] < 0).sum()

    print(f"\nNegative Rainfall Values : {negative:,}")


def check_coordinates(df):

    invalid_lat = (
        (df["centroid_lat"] < -90)
        | (df["centroid_lat"] > 90)
    ).sum()

    invalid_lon = (
        (df["centroid_lon"] < -180)
        | (df["centroid_lon"] > 180)
    ).sum()

    print(f"\nInvalid Latitude : {invalid_lat:,}")

    print(f"Invalid Longitude : {invalid_lon:,}")


def validate_dates(df):
    """
    Validate the date column.
    """

    invalid_dates = df["date"].isna().sum()

    print(f"\nInvalid Dates : {invalid_dates:,}")

    print("Date Range")

    print(df["date"].min())

    print(df["date"].max())

def check_memory(df):

    memory = df.memory_usage(deep=True).sum() / 1024**2

    print(f"\nMemory Usage : {memory:.2f} MB")

def investigate_missing_rainfall(df):
    missing = df[df["rainfall_mm"].isna()]

    print("\nMissing Rainfall Samples")
    print(missing.head())

def rainfall_missing_analysis(df):
    """
    Analyze missing rainfall values.
    """

    missing = df[df["rainfall_mm"].isna()]

    print("=" * 60)
    print("Missing Rainfall Analysis")
    print("=" * 60)

    print(f"Total Missing : {len(missing):,}")

    print("\nTop Observation Locations")

    print(
        missing["village"]
        .value_counts()
        .head(20)
    )

    print("\nTop Mandals")

    print(
        missing["mandal"]
        .value_counts()
        .head(20)
    )

    print("\nTop Districts")

    print(
        missing["district"]
        .value_counts()
        .head(20)
    )


def validate_location_coordinates(df):
    """
    Check whether each observation location has exactly one latitude and longitude.
    """

    coord_check = (
        df.groupby(["district", "mandal", "village"])
          .agg(
              lat_count=("centroid_lat", "nunique"),
              lon_count=("centroid_lon", "nunique")
          )
    )

    inconsistent = coord_check[
        (coord_check["lat_count"] > 1) |
        (coord_check["lon_count"] > 1)
    ]

    print("\nCoordinate Consistency Check")
    print("-" * 40)

    if inconsistent.empty:
        print("✓ All observation locations have consistent coordinates.")
    else:
        print(f"Found {len(inconsistent)} inconsistent locations.")
        print(inconsistent.head())

        
def validate_dataset(df):

    print("=" * 60)

    validation_steps = [
        validate_columns,
        check_missing_values,
        check_duplicates,
        check_negative_rainfall,
        check_coordinates,
        validate_location_coordinates,
        validate_dates,
        investigate_missing_rainfall,
        rainfall_missing_analysis,
        check_memory
    ]

    for step in validation_steps:
        step(df)

    print("\n✓ Validation Completed")

    print(df[["district", "mandal", "village"]].drop_duplicates().shape)

    print(df[["centroid_lat", "centroid_lon"]].drop_duplicates().shape)

    forest = df[
        (df["district"] == "Alluri Sitharama Raju") &
        (df["mandal"] == "Ananthagiri") &
        (df["village"] == "Forest")
    ]

    print(
        forest[["centroid_lat", "centroid_lon"]]
        .drop_duplicates()
        .shape
    )

    print(df["centroid_lat"].nunique())
    print(df["centroid_lon"].nunique())

    print(
    df.groupby(["centroid_lat", "centroid_lon"])
      .size()
      .describe()
    )

    print(df.groupby(["centroid_lat", "centroid_lon"]).ngroups)
    print(
    df.groupby(
        ["district", "mandal", "village", "centroid_lat", "centroid_lon"]
    ).ngroups
)
    
    print(
    df.groupby(
        [
            "district",
            "mandal",
            "village",
            "centroid_lat",
            "centroid_lon",
            "date"
        ]
    ).size().max()
)