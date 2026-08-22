"""
About Page

Weather Early Warning System
"""

import streamlit as st

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

# -------------------------------------------------------

st.title("ℹ️ About the Project")

st.markdown(
"""
# Weather Early Warning System

An intelligent Machine Learning and GIS based platform for
predicting rainfall and assessing flood risk in Andhra Pradesh.

This project combines historical rainfall analysis,
feature engineering, XGBoost regression,
recursive forecasting and GIS spatial analysis
to support disaster preparedness.
"""
)

st.divider()

# -------------------------------------------------------
# Objective
# -------------------------------------------------------

st.header("🎯 Project Objective")

st.write("""
The objective of this project is to:

- Predict future monthly rainfall.
- Estimate flood risk using GIS features.
- Provide early warning information.
- Help disaster management authorities.
- Improve preparedness through data-driven forecasting.
""")

st.divider()

# -------------------------------------------------------
# Technologies
# -------------------------------------------------------

st.header("🛠 Technology Stack")

c1, c2 = st.columns(2)

with c1:

    st.subheader("Programming")

    st.markdown("""
- Python
- Pandas
- NumPy
- Scikit-Learn
- XGBoost
""")

    st.subheader("Visualization")

    st.markdown("""
- Streamlit
- Plotly
- Folium
""")

with c2:

    st.subheader("Data")

    st.markdown("""
- Rainfall Dataset
- GIS Dataset
- Parquet Files
""")

    st.subheader("Storage")

    st.markdown("""
- Joblib
- Parquet
""")

st.divider()

# -------------------------------------------------------
# Machine Learning Pipeline
# -------------------------------------------------------

st.header("🧠 Machine Learning Pipeline")

st.markdown("""
1. Data Collection

2. Data Cleaning

3. Monthly Aggregation

4. GIS Feature Engineering

5. Time Feature Engineering

6. Lag Features

7. Rolling Features

8. Trend Features

9. XGBoost Training

10. Recursive Forecasting

11. Flood Risk Assessment

12. Streamlit Dashboard
""")

st.divider()

# -------------------------------------------------------
# Model Information
# -------------------------------------------------------

st.header("📈 Model Information")

metric1, metric2, metric3 = st.columns(3)

metric1.metric(
    "Model",
    "XGBoost"
)

metric2.metric(
    "Forecast",
    "12 Months"
)

metric3.metric(
    "Prediction",
    "Recursive"
)

st.divider()

# -------------------------------------------------------
# Features
# -------------------------------------------------------

st.header("⭐ Key Features")

st.markdown("""
### Data Engineering

- Rainfall preprocessing
- GIS integration
- Monthly aggregation

### Machine Learning

- XGBoost Regression
- Recursive Forecasting
- Feature Engineering

### GIS

- Canal Distance
- Embankment Distance
- River Information

### Dashboard

- Rainfall Prediction
- Historical Analysis
- Analytics Dashboard
- GIS Map
- CSV Export
""")

st.divider()

# -------------------------------------------------------
# Folder Structure
# -------------------------------------------------------

st.header("📁 Project Structure")

st.code(
"""
weather_warning_system/

│

├── app.py

├── pages/

│   ├── 1_Prediction.py

│   ├── 2_History.py

│   ├── 3_Analytics.py

│   ├── 4_GIS_Map.py

│   └── 5_About.py

│

├── src/

│   ├── prediction/

│   ├── training/

│   ├── dashboard/

│   ├── feature_engineering/

│   └── gis/

│

├── models/

├── data/

├── reports/

└── assets/
"""
)

st.divider()

# -------------------------------------------------------
# Future Enhancements
# -------------------------------------------------------

st.header("🚀 Future Enhancements")

st.markdown("""
- Real-time weather API integration
- Live rainfall monitoring
- SMS and Email alerts
- Mobile application
- Deep Learning forecasting
- Cloud deployment
- Multi-state support
""")

st.divider()

# -------------------------------------------------------
# Developer
# -------------------------------------------------------

st.header("👨‍💻 Developer")

st.info(
"""
**Weather Early Warning System**

Final Year B.Tech Project

Computer Science Engineering (AI & ML)

Machine Learning | GIS | Streamlit | XGBoost
"""
)

st.success("Thank you for exploring the Weather Early Warning System!")