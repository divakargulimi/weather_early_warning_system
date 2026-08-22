"""
Creates observation location GeoDataFrame.
"""

import geopandas as gpd
import pandas as pd


def create_observation_points():

    print("=" * 70)
    print("CREATING OBSERVATION POINTS")
    print("=" * 70)

    df = pd.read_parquet(
        "data/processed/rainfall_master.parquet"
    )

    points = (
        df[
            [
                "location_id",
                "district",
                "mandal",
                "observation_location",
                "latitude",
                "longitude",
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    print(f"Observation Locations : {len(points):,}")

    gdf = gpd.GeoDataFrame(
        points,
        geometry=gpd.points_from_xy(
            points.longitude,
            points.latitude,
        ),
        crs="EPSG:4326",
    )

    return gdf