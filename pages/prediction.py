"""
Prediction Dashboard
"""

import streamlit as st
import plotly.express as px

from src.prediction.history_loader import get_all_locations
from src.prediction.prediction_pipeline import RainfallPredictionPipeline


st.set_page_config(
    page_title="Rainfall Prediction",
    page_icon="🌧️",
    layout="wide"
)

st.title("🌧️ Rainfall Prediction Dashboard")

# ---------------------------------------------------------
# Load Locations
# ---------------------------------------------------------

locations = get_all_locations()

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

st.sidebar.header("Prediction Settings")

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

location_df = locations.loc[
    (locations["district"] == district) &
    (locations["mandal"] == mandal)
]

observation = st.sidebar.selectbox(
    "Observation Location",
    location_df["observation_location"]
)

location_id = location_df.loc[
    location_df["observation_location"] == observation,
    "location_id"
].iloc[0]

forecast_year = st.sidebar.number_input(
    "Forecast Start Year",
    min_value=2026,
    max_value=2050,
    value=2026
)

forecast_month = st.sidebar.selectbox(
    "Forecast Start Month",
    list(range(1, 13))
)

horizon = st.sidebar.slider(
    "Forecast Horizon (Months)",
    1,
    12,
    12
)

predict = st.sidebar.button("Predict")

# ---------------------------------------------------------

if predict:

    with st.spinner("Generating Forecast..."):

        pipeline = RainfallPredictionPipeline()

        result = pipeline.predict(
            location_id=location_id,
            start_year=forecast_year,
            start_month=forecast_month,
            horizon=horizon,
        )

    forecast = result["forecast"]
    risk = result["risk"]
    summary = result["summary"]
    location = result["location"]

    # ---------------------------------------------------------
    # KPI
    # ---------------------------------------------------------

    st.subheader("Forecast Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Maximum Rainfall",
        f"{summary['maximum_rainfall']:.2f} mm"
    )

    c2.metric(
        "Average Rainfall",
        f"{summary['average_rainfall']:.2f} mm"
    )

    c3.metric(
        "Highest Risk",
        summary["highest_risk"]
    )

    c4.metric(
        "Forecast Months",
        summary["forecast_months"]
    )

    st.divider()

    # ---------------------------------------------------------
    # Forecast Table
    # ---------------------------------------------------------

    st.subheader("Rainfall Forecast")

    st.dataframe(
        forecast,
        width="stretch"
    )

    # ---------------------------------------------------------
    # Risk Table
    # ---------------------------------------------------------

    st.subheader("Flood Risk")

    st.dataframe(
        risk,
        width="stretch"
    )

    # ---------------------------------------------------------
    # Rainfall Chart
    # ---------------------------------------------------------

    st.subheader("Rainfall Trend")

    fig = px.line(
        forecast,
        x="month",
        y="predicted_rainfall",
        markers=True,
        title="Predicted Rainfall"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    # ---------------------------------------------------------
    # Risk Chart
    # ---------------------------------------------------------

    st.subheader("Flood Risk Trend")

    fig2 = px.bar(
        risk,
        x="month",
        y="risk_score",
        color="risk_level",
        title="Flood Risk Score"
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )

    # ---------------------------------------------------------
    # Location Information
    # ---------------------------------------------------------

    st.subheader("Location Information")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "District",
            location["district"]
        )

        st.metric(
            "Mandal",
            location["mandal"]
        )

        st.metric(
            "Nearest River",
            location["nearest_river"]
        )

    with col2:

        st.metric(
            "Canal Distance",
            f"{location['distance_to_canal_m']:.0f} m"
        )

        st.metric(
            "Embankment Distance",
            f"{location['distance_to_embankment_m']:.0f} m"
        )

        st.metric(
            "Canal Type",
            location["canal_type"]
        )

    # ---------------------------------------------------------
    # Download
    # ---------------------------------------------------------

    csv = forecast.to_csv(index=False)

    st.download_button(
        "⬇ Download Forecast CSV",
        csv,
        "forecast.csv",
        "text/csv"
    )