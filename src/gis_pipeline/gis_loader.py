"""
Loads GIS shapefiles.
"""

from pathlib import Path
import geopandas as gpd


CANAL_PATH = Path("data/raw/gis/Canals.shp")
EMBANKMENT_PATH = Path("data/raw/gis/Embankments.shp")


def load_gis_layers():

    print("=" * 70)
    print("LOADING GIS DATA")
    print("=" * 70)

    canals = gpd.read_file(CANAL_PATH)

    embankments = gpd.read_file(EMBANKMENT_PATH)

    print(f"\nCanals : {len(canals):,}")

    print(f"Embankments : {len(embankments):,}")

    print(f"\nCanal CRS : {canals.crs}")

    print(f"Embankment CRS : {embankments.crs}")

    return canals, embankments