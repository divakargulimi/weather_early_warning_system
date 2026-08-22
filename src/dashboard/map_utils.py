import folium


def create_location_map(location, risk_level):

    lat = float(location["latitude"])
    lon = float(location["longitude"])

    color = {
        "Low": "green",
        "Moderate": "orange",
        "High": "red",
        "Extreme": "darkred",
    }.get(risk_level, "blue")

    m = folium.Map(
        location=[lat, lon],
        zoom_start=12,
        control_scale=True
    )

    popup = f"""
    <b>{location['observation_location']}</b><br>
    District : {location['district']}<br>
    Mandal : {location['mandal']}<br>
    Canal : {location['canal_type']}<br>
    River : {location['nearest_river']}<br>
    Risk : {risk_level}
    """

    folium.Marker(
        [lat, lon],
        popup=popup,
        tooltip=location["observation_location"],
        icon=folium.Icon(
            color=color,
            icon="cloud"
        )
    ).add_to(m)

    folium.Circle(
        [lat, lon],
        radius=1000,
        color=color,
        fill=True,
        fill_opacity=0.2
    ).add_to(m)

    return m