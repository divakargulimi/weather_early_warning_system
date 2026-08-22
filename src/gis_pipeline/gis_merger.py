"""
Merge ML features with GIS features.
"""

from pathlib import Path
import pandas as pd

ML_DATA = Path("data/processed/ml_dataset.parquet")
GIS_DATA = Path("data/processed/gis_features.parquet")
OUTPUT = Path("data/processed/final_ml_dataset.parquet")


def merge_ml_gis():

    print("=" * 70)
    print("MERGING ML + GIS DATASETS")
    print("=" * 70)

    ml = pd.read_parquet(ML_DATA)
    gis = pd.read_parquet(GIS_DATA)

    print(f"ML Dataset  : {ml.shape}")
    print(f"GIS Dataset : {gis.shape}")

    # Keep only GIS-specific columns to avoid duplicates
    gis = gis[
        [
            "location_id",
            "distance_to_canal_m",
            "canal_name",
            "canal_type",
            "nearest_embankment",
            "nearest_river",
            "distance_to_embankment_m",
            "within_250m_canal",
            "within_500m_canal",
            "within_1000m_canal",
            "within_5000m_canal",
            "within_10000m_canal",
            "within_500m_embankment",
            "within_1000m_embankment",
            "within_5000m_embankment",
            "within_10000m_embankment",
            "within_25000m_embankment",
            "within_50000m_embankment",
            "canal_distance_band",
            "embankment_distance_band",
        ]
    ]

    final_df = ml.merge(
        gis,
        on="location_id",
        how="left",
        validate="many_to_one",   # Ensures one GIS record per location
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    final_df.to_parquet(OUTPUT, index=False)

    print("\nFinal Dataset Created")
    print(final_df.shape)

    print(f"\nSaved to: {OUTPUT}")

    return final_df


if __name__ == "__main__":
    merge_ml_gis()