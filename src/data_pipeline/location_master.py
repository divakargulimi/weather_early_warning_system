"""
Creates a master table of observation locations.
"""

from pathlib import Path
import pandas as pd

GIS_DATA = Path("data/processed/gis_features.parquet")
OUTPUT = Path("data/processed/location_master.parquet")


def create_location_master():

    print("=" * 70)
    print("CREATING LOCATION MASTER")
    print("=" * 70)

    df = pd.read_parquet(GIS_DATA)

    master = (
        df[
            [
                "location_id",
                "district",
                "mandal",
                "observation_location",
                "latitude",
                "longitude",
                "distance_to_canal_m",
                "distance_to_embankment_m",
                "canal_type",
                "nearest_river",
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    master.to_parquet(OUTPUT, index=False)

    print(f"Rows : {len(master):,}")
    print(f"Saved : {OUTPUT}")

    return master


if __name__ == "__main__":
    create_location_master()