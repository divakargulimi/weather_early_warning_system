import streamlit as st

st.set_page_config(
    page_title="Weather Warning System",
    page_icon="🌧️",
    layout="wide",
)

st.title("🌧️ Weather Early Warning System")

st.markdown("""
## Andhra Pradesh Rainfall & Flood Forecasting Platform

This application predicts future rainfall using Machine Learning and estimates flood risk using GIS-based spatial features.

### Modules

- 🌧️ Rainfall Prediction
- 🌊 Flood Risk Assessment
- 📈 Historical Analysis
- 📊 Analytics Dashboard
""")

st.success("Use the left sidebar to navigate between pages.")

c1, c2, c3 = st.columns(3)

c1.metric("ML Model", "XGBoost")
c2.metric("Forecast", "12 Months")
c3.metric("Locations", "15,585")