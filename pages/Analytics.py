"""
Analytics Dashboard

Weather Early Warning System
"""

import streamlit as st
import plotly.express as px

from src.dashboard.analytics import AnalyticsDashboard

# ------------------------------------------------------
# Page Configuration
# ------------------------------------------------------

st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Rainfall Analytics Dashboard")

st.markdown(
    "Comprehensive analytics of the complete rainfall dataset."
)

# ------------------------------------------------------
# Load Dataset
# ------------------------------------------------------

dashboard = AnalyticsDashboard()

summary = dashboard.dataset_summary()

district = dashboard.district_summary()

monthly = dashboard.monthly_summary()

seasonal = dashboard.seasonal_summary()

canals = dashboard.canal_statistics()

embankments = dashboard.embankment_statistics()

top_locations = dashboard.top_locations()

corr = dashboard.correlation_matrix()

# ------------------------------------------------------
# KPI Cards
# ------------------------------------------------------

st.subheader("Dataset Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Rows",
    f"{summary['rows']:,}"
)

c2.metric(
    "Locations",
    summary["locations"]
)

c3.metric(
    "Districts",
    summary["districts"]
)

c4.metric(
    "Years",
    f"{summary['year_start']} - {summary['year_end']}"
)

st.divider()

# ------------------------------------------------------
# District Comparison
# ------------------------------------------------------

st.subheader("District Average Rainfall")

fig = px.bar(
    district,
    x="district",
    y="Average_Rainfall",
    color="Average_Rainfall",
    title="Average Rainfall by District"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ------------------------------------------------------
# Monthly Rainfall
# ------------------------------------------------------

st.subheader("Average Monthly Rainfall")

fig = px.line(
    monthly,
    x="month",
    y="Average_Rainfall",
    markers=True,
    title="Monthly Rainfall"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ------------------------------------------------------
# Seasonal Rainfall
# ------------------------------------------------------

if not seasonal.empty:

    st.subheader("Seasonal Rainfall")

    fig = px.bar(
        seasonal,
        x="season",
        y="Average_Rainfall",
        color="season"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

# ------------------------------------------------------
# Canal Statistics
# ------------------------------------------------------

if not canals.empty:

    st.subheader("Canal Distribution")

    fig = px.pie(
        canals,
        names="canal_type",
        values="Count"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

# ------------------------------------------------------
# Embankment Statistics
# ------------------------------------------------------

if not embankments.empty:

    st.subheader("Embankment Distance")

    fig = px.bar(
        embankments,
        x="embankment_distance_band",
        y="Count",
        color="Count"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

# ------------------------------------------------------
# Top Locations
# ------------------------------------------------------

st.subheader("Top Rainfall Observation Locations")

st.dataframe(
    top_locations,
    width="stretch"
)

# ------------------------------------------------------
# Correlation Matrix
# ------------------------------------------------------

st.subheader("Correlation Matrix")

fig = px.imshow(
    corr,
    aspect="auto",
    color_continuous_scale="RdBu_r"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# ------------------------------------------------------
# Download Dataset
# ------------------------------------------------------

st.subheader("Export")

st.download_button(
    "⬇ Download Analytics Dataset",
    dashboard.export_csv(),
    "analytics_dataset.csv",
    "text/csv"
)