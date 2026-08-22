"""
Computes nearest canal and embankment for every
rainfall observation location.
"""

import geopandas as gpd


def create_distance_features(
    observation_points,
    canals,
    embankments,
):

    print("=" * 70)
    print("CREATING DISTANCE FEATURES")
    print("=" * 70)

    # =====================================================
    # Nearest Canal
    # =====================================================

    print("\nFinding nearest canal...")

    canal_features = gpd.sjoin_nearest(
        observation_points,
        canals[
            [
                "canal_name",
                "canal_type",
                "geometry",
            ]
        ],
        how="left",
        distance_col="distance_to_canal_m",
    )

    canal_features = canal_features.drop(
        columns=["index_right"]
    )

    # =====================================================
    # Nearest Embankment
    # =====================================================

    print("Finding nearest embankment...")

    embankment_features = gpd.sjoin_nearest(
        observation_points,
        embankments[
            [
                "name",
                "river",
                "geometry",
            ]
        ],
        how="left",
        distance_col="distance_to_embankment_m",
    )

    embankment_features = embankment_features.drop(
        columns=["index_right"]
    )

    # =====================================================
    # Merge
    # =====================================================

    gis = canal_features.merge(

        embankment_features[
            [
                "location_id",
                "name",
                "river",
                "distance_to_embankment_m",
            ]
        ],

        on="location_id",

        how="left",

    )

    gis = gis.drop_duplicates(subset=["location_id"]).reset_index(drop=True)

    gis = gis.rename(

        columns={

            "name": "nearest_embankment",

            "river": "nearest_river",

        }

    )

    print("\nDistance Features Created")

    print(f"Rows : {len(gis):,}")

    print("gis_shape",gis.shape)
    print("unique locations",gis["location_id"].nunique())

    return gis