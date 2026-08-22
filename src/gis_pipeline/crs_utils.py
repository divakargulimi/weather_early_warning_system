"""
Projects GIS layers into metric CRS.
"""

TARGET_CRS = "EPSG:32645"


def project_layers(
    observation_points,
    canals,
    embankments,
):

    observation_points = observation_points.to_crs(TARGET_CRS)

    canals = canals.to_crs(TARGET_CRS)

    embankments = embankments.to_crs(TARGET_CRS)

    return (
        observation_points,
        canals,
        embankments,
    )