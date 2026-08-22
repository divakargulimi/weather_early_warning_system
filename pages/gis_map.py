import streamlit as st
from streamlit_folium import st_folium

from src.prediction.history_loader import get_all_locations, get_location
from src.dashboard.map_utils import create_location_map

st.set_page_config(
    page_title="GIS Map",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ GIS Location Viewer")

locations = get_all_locations()

district = st.sidebar.selectbox(
    "District",
    sorted(locations["district"].unique())
)

mandals = sorted(
    locations.loc[
        locations["district"] == district,
        "mandal"
    ].unique()
)

mandal = st.sidebar.selectbox(
    "Mandal",
    mandals
)

filtered = locations[
    (locations["district"] == district) &
    (locations["mandal"] == mandal)
]

observation = st.sidebar.selectbox(
    "Observation Location",
    filtered["observation_location"]
)

location_id = filtered.loc[
    filtered["observation_location"] == observation,
    "location_id"
].iloc[0]

location = get_location(location_id)

risk_level = st.sidebar.selectbox(
    "Risk Level",
    ["Low", "Moderate", "High", "Extreme"]
)

m = create_location_map(location, risk_level)

st_folium(
    m,
    width=1200,
    height=600
)