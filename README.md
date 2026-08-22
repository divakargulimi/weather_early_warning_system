# 🌦️ Weather Early Warning System using Machine Learning & GIS

## 📌 Overview

The **Weather Early Warning System** is an end-to-end Machine Learning and GIS-based application that predicts monthly rainfall and assesses flood risk using historical weather data and spatial geographic information.

The system processes historical rainfall observations, performs extensive feature engineering, trains an XGBoost regression model, generates recursive multi-month forecasts, and visualizes predictions through an interactive Streamlit dashboard.

---

# 🎯 Objectives

- Predict monthly rainfall for observation locations.
- Generate 12-month recursive rainfall forecasts.
- Assess flood risk using rainfall prediction and GIS features.
- Visualize historical and predicted rainfall.
- Provide an interactive decision support system.

---

# 🛠 Technology Stack

### Programming

- Python

### Data Processing

- Pandas
- NumPy
- PyArrow

### Machine Learning

- Scikit-learn
- XGBoost
- Joblib

### Visualization

- Plotly
- Streamlit
- Folium

### GIS

- Latitude & Longitude
- Canal Information
- River Information
- Embankment Information

---

# 📂 Project Structure

```
weather_warning_system/

│

├── app.py

├── pages/
│   ├── Home
│   ├── Prediction
│   ├── History
│   ├── Analytics
│   ├── GIS_Map
│   └── About

├── assets/

├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/

├── models/
│   ├── xgboost_model.pkl
│   ├── feature_columns.pkl
│   └── label_encoders.pkl

├── reports/

├── src/
│
├── data_processing/
│
├── gis/
│
├── feature_engineering/
│
├── training/
│
├── prediction/
│
└── dashboard/

```

---

# 🚀 Complete Project Pipeline

```
Raw Rainfall Data
        │
        ▼
Data Cleaning
        │
        ▼
Monthly Aggregation
        │
        ▼
GIS Feature Integration
        │
        ▼
Location Master Creation
        │
        ▼
Feature Engineering
        │
        ▼
Target Variable Creation
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Model Serialization
        │
        ▼
Recursive Prediction Engine
        │
        ▼
Flood Risk Assessment
        │
        ▼
Streamlit Dashboard
```

---

# 📊 Phase 1 — Data Engineering

### Raw Dataset

- Historical rainfall observations
- Geographic observation locations
- GIS spatial information

### Processing

- Removed duplicates
- Missing value handling
- Data validation
- Data type optimization
- Monthly rainfall aggregation
- Memory optimization
- Saved processed dataset as Parquet

Output

```
processed/
rainfall_monthly.parquet
```

---

# 🌍 Phase 2 — GIS Feature Engineering

Integrated spatial information including

- Latitude
- Longitude
- Canal Distance
- Canal Type
- River Name
- Embankment Distance
- Distance Bands

Created

```
gis_features.parquet

location_master.parquet
```

---

# ⚙ Phase 3 — Feature Engineering

Generated machine learning features.

## Time Features

- Month
- Quarter
- Season
- Monsoon Indicator
- Month Sin Encoding
- Month Cos Encoding

---

## Lag Features

Created

- Lag 1
- Lag 2
- Lag 3
- Lag 6
- Lag 12

for

- Monthly Rainfall
- Average Rainfall
- Rainy Days

---

## Rolling Features

Generated

- Rolling Mean
- Rolling Sum
- Rolling Max
- Rolling Standard Deviation

using

- 3 Months
- 6 Months
- 12 Months

---

## Trend Features

Created

- Monthly Difference
- Percentage Change
- Cumulative Rainfall
- Expanding Mean
- Historical Maximum
- Rainfall Anomaly
- Z-score

---

## Target Variables

Regression Target

```
Next Month Rainfall
```

Classification Target

```
Rainfall Category
```

---

# 🤖 Phase 4 — Machine Learning

Algorithm

```
XGBoost Regressor
```

Pipeline

- Train-Test Split
- Feature Selection
- Label Encoding
- Model Training
- Hyperparameter Configuration
- Prediction
- Evaluation

Saved Models

```
xgboost_model.pkl

feature_columns.pkl

label_encoders.pkl
```

Evaluation Metrics

- MAE
- RMSE
- R² Score

---

# 🔮 Phase 5 — Recursive Prediction Engine

Prediction Components

- History Loader
- Model Loader
- Forecast State
- Feature Builder
- Recursive Prediction Pipeline

Workflow

```
Current Month

↓

Predict Month +1

↓

Update Features

↓

Predict Month +2

↓

Repeat

↓

12 Month Forecast
```

---

# 🌊 Phase 6 — Flood Risk Assessment

Risk Factors

- Predicted Rainfall
- Canal Distance
- Embankment Distance
- GIS Features

Risk Levels

- Low
- Moderate
- High
- Extreme

Generated

- Risk Score
- Warning Message
- Flood Category

---

# 📈 Phase 7 — Dashboard

Built using

```
Streamlit
```

Pages

### Home

- Project Overview
- System Information

### Prediction

- Rainfall Forecast
- Risk Assessment
- Charts
- CSV Export

### History

- Historical Rainfall
- Monthly Trends
- Seasonal Analysis
- Statistics

### Analytics

- District Analytics
- Monthly Analytics
- Seasonal Analytics
- Correlation Matrix
- Top Locations

### GIS Map

- Interactive Map
- Observation Locations
- Risk Visualization

### About

- Project Details
- Technology Stack
- Architecture
- Pipeline

---

# 📊 Visualization

Implemented using

- Plotly
- Folium

Visualizations

- Line Charts
- Bar Charts
- Histogram
- Pie Charts
- Correlation Heatmap
- Interactive GIS Maps

---

# 📁 Model Artifacts

```
models/

xgboost_model.pkl

feature_columns.pkl

label_encoders.pkl
```

# 📦 Requirements

- Python 3.10+
- Streamlit
- Pandas
- NumPy
- XGBoost
- Scikit-learn
- Plotly
- Folium
- Joblib
- PyArrow

---

# 🚀 Future Enhancements

- Real-time Weather API
- Live Rainfall Monitoring
- Deep Learning Forecasting
- SMS Alerts
- Email Alerts
- Cloud Deployment
- Mobile Application
- Multi-State Forecasting

---

# 👨‍💻 Author

**Gulimi Divakar**

B.Tech Computer Science Engineering (AI & ML)

Machine Learning | Data Science | GIS | Python | Streamlit