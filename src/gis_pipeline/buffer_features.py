"""
Creates GIS buffer indicators and distance bands.
"""

import pandas as pd


# --------------------------------------------------------
# Canal Buffer Features
# --------------------------------------------------------

def create_canal_buffers(df):

    print("=" * 70)
    print("Creating Canal Buffer Features")
    print("=" * 70)

    canal_buffers = [250, 500, 1000, 5000, 10000]

    for distance in canal_buffers:

        df[f"within_{distance}m_canal"] = (
            df["distance_to_canal_m"] <= distance
        ).astype("int8")

    return df


# --------------------------------------------------------
# Embankment Buffer Features
# --------------------------------------------------------

def create_embankment_buffers(df):

    print("=" * 70)
    print("Creating Embankment Buffer Features")
    print("=" * 70)

    embankment_buffers = [
        500,
        1000,
        5000,
        10000,
        25000,
        50000,
    ]

    for distance in embankment_buffers:

        df[f"within_{distance}m_embankment"] = (
            df["distance_to_embankment_m"] <= distance
        ).astype("int8")

    return df


# --------------------------------------------------------
# Distance Bands
# --------------------------------------------------------

def create_distance_bands(df):

    print("=" * 70)
    print("Creating Distance Bands")
    print("=" * 70)

    canal_bins = [
        0,
        250,
        500,
        1000,
        5000,
        10000,
        float("inf"),
    ]

    canal_labels = [
        "0-250m",
        "250-500m",
        "500m-1km",
        "1-5km",
        "5-10km",
        ">10km",
    ]

    df["canal_distance_band"] = pd.cut(
        df["distance_to_canal_m"],
        bins=canal_bins,
        labels=canal_labels,
        include_lowest=True,
    )

    embankment_bins = [
        0,
        500,
        1000,
        5000,
        10000,
        25000,
        50000,
        float("inf"),
    ]

    embankment_labels = [
        "0-500m",
        "500m-1km",
        "1-5km",
        "5-10km",
        "10-25km",
        "25-50km",
        ">50km",
    ]

    df["embankment_distance_band"] = pd.cut(
        df["distance_to_embankment_m"],
        bins=embankment_bins,
        labels=embankment_labels,
        include_lowest=True,
    )

    return df


# --------------------------------------------------------
# Master Function
# --------------------------------------------------------

def create_buffer_features(df):

    df = create_canal_buffers(df)

    df = create_embankment_buffers(df)

    df = create_distance_bands(df)

    print("\n✓ GIS Buffer Features Created")

    return df