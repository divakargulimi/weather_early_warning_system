"""
Complete GIS Feature Engineering Pipeline
"""

from pathlib import Path

from src.gis_pipeline.gis_loader import load_gis_layers
from src.gis_pipeline.observation_points import create_observation_points
from src.gis_pipeline.crs_utils import project_layers
from src.gis_pipeline.distance_features import create_distance_features
from src.gis_pipeline.buffer_features import create_buffer_features


OUTPUT = Path("data/processed/gis_features.parquet")


def run_gis_pipeline():

    print("=" * 70)
    print("GIS FEATURE ENGINEERING PIPELINE")
    print("=" * 70)

    # ---------------------------------------------------------
    # Load GIS Layers
    # ---------------------------------------------------------

    canals, embankments = load_gis_layers()

    # ---------------------------------------------------------
    # Create Observation Points
    # ---------------------------------------------------------

    observation_points = create_observation_points()

    # ---------------------------------------------------------
    # Project to Metric CRS
    # ---------------------------------------------------------

    observation_points, canals, embankments = project_layers(
        observation_points,
        canals,
        embankments,
    )

    print("\nProjection Completed")

    print(f"Observation CRS : {observation_points.crs}")
    print(f"Canal CRS       : {canals.crs}")
    print(f"Embankment CRS  : {embankments.crs}")

    # ---------------------------------------------------------
    # Distance Features
    # ---------------------------------------------------------

    gis = create_distance_features(
        observation_points,
        canals,
        embankments,
    )

    # ---------------------------------------------------------
    # Buffer Features
    # ---------------------------------------------------------

    gis = create_buffer_features(gis)

    # ---------------------------------------------------------
    # Remove Duplicates (Safety Check)
    # ---------------------------------------------------------

    gis = (
        gis.drop_duplicates(subset=["location_id"])
           .reset_index(drop=True)
    )

    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    print("\n" + "=" * 70)
    print("GIS DATASET SUMMARY")
    print("=" * 70)

    print(f"Shape              : {gis.shape}")
    print(f"Unique Locations   : {gis['location_id'].nunique()}")

    print("\nDistance Statistics")

    print(
        gis[
            [
                "distance_to_canal_m",
                "distance_to_embankment_m",
            ]
        ].describe()
    )

    print("\nCanal Distance Bands")

    print(
        gis["canal_distance_band"]
        .value_counts()
        .sort_index()
    )

    print("\nEmbankment Distance Bands")

    print(
        gis["embankment_distance_band"]
        .value_counts()
        .sort_index()
    )

    # ---------------------------------------------------------
    # Save Dataset
    # ---------------------------------------------------------

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    gis.to_parquet(
        OUTPUT,
        index=False,
    )

    print("\n" + "=" * 70)
    print("GIS FEATURES SAVED SUCCESSFULLY")
    print("=" * 70)

    print(f"Saved To : {OUTPUT}")

    return gis


if __name__ == "__main__":

    run_gis_pipeline()