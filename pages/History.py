"""
History Dashboard

Displays historical rainfall statistics for a selected location.
"""

import streamlit as st
import plotly.express as px

from src.prediction.history_loader import get_all_locations
from src.dashboard.history import HistoryDashboard


# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="History",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Historical Rainfall Dashboard")

# ---------------------------------------------------
# Load Locations
# ---------------------------------------------------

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

# ---------------------------------------------------
# Load History
# ---------------------------------------------------

dashboard = HistoryDashboard(location_id)

history = dashboard.get_history()

stats = dashboard.statistics()

yearly = dashboard.yearly_summary()

monthly = dashboard.monthly_summary()

seasonal = dashboard.seasonal_summary()

# ---------------------------------------------------
# KPI Cards
# ---------------------------------------------------

st.subheader("Rainfall Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Rainfall",
    f"{stats['average_rainfall']:.2f} mm"
)

c2.metric(
    "Maximum Rainfall",
    f"{stats['maximum_rainfall']:.2f} mm"
)

c3.metric(
    "Minimum Rainfall",
    f"{stats['minimum_rainfall']:.2f} mm"
)

c4.metric(
    "Years",
    stats["years"]
)

st.divider()

# ---------------------------------------------------
# Monthly Average Rainfall
# ---------------------------------------------------

st.subheader("Monthly Average Rainfall")

fig = px.line(
    monthly,
    x="month",
    y="average_rainfall",
    markers=True,
    title="Average Monthly Rainfall"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ---------------------------------------------------
# Yearly Rainfall
# ---------------------------------------------------

st.subheader("Yearly Rainfall")

fig = px.bar(
    yearly,
    x="year",
    y="total_rainfall",
    title="Total Rainfall by Year"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ---------------------------------------------------
# Seasonal Rainfall
# ---------------------------------------------------

if not seasonal.empty:

    st.subheader("Seasonal Rainfall")

    fig = px.bar(
        seasonal,
        x="season",
        y="average_rainfall",
        color="season",
        title="Average Rainfall by Season"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

# ---------------------------------------------------
# Rainfall Distribution
# ---------------------------------------------------

st.subheader("Rainfall Distribution")

fig = px.histogram(
    history,
    x="monthly_total_rainfall",
    nbins=30,
    title="Monthly Rainfall Distribution"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ---------------------------------------------------
# Top Rainfall Months
# ---------------------------------------------------

st.subheader("Top Rainfall Months")

st.dataframe(
    dashboard.top_rainfall_months(),
    width="stretch"
)

# ---------------------------------------------------
# Historical Dataset
# ---------------------------------------------------

st.subheader("Historical Dataset")

st.dataframe(
    history,
    width="stretch"
)

# ---------------------------------------------------
# Download
# ---------------------------------------------------

st.download_button(
    "⬇ Download Historical Data",
    dashboard.export_csv(),
    file_name="historical_rainfall.csv",
    mime="text/csv"
)