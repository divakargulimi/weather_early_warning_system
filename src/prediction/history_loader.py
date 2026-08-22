"""
Loads all datasets required for prediction.
"""

from pathlib import Path
from functools import lru_cache

import pandas as pd

ML_DATA = Path("data/processed/final_ml_dataset.parquet")
LOCATION_DATA = Path("data/processed/location_master.parquet")


@lru_cache(maxsize=1)
def load_ml_dataset():

    print("Loading ML Dataset...")

    return pd.read_parquet(ML_DATA)


@lru_cache(maxsize=1)
def load_location_master():

    print("Loading Location Master...")

    return pd.read_parquet(LOCATION_DATA)


def get_history(location_id):

    df = load_ml_dataset()

    history = (
        df[df["location_id"] == location_id]
        .sort_values(["year", "month"])
        .reset_index(drop=True)
    )

    return history


def get_location(location_id):

    master = load_location_master()

    row = master[
        master["location_id"] == location_id
    ]

    if row.empty:
        raise ValueError(f"{location_id} not found.")

    return row.iloc[0]


def get_all_locations():

    return load_location_master()[
        [
            "location_id",
            "district",
            "mandal",
            "observation_location",
        ]
    ]


if __name__ == "__main__":

    locations = get_all_locations()

    print(locations.head())

    sample = locations.iloc[0]["location_id"]

    history = get_history(sample)

    print(history.tail())