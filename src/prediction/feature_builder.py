"""
Builds model-ready features for recursive forecasting.
"""

import pandas as pd

from src.feature_engineering.time_features import add_time_features
from src.feature_engineering.lag_features import create_lag_features
from src.feature_engineering.rolling_features import create_rolling_features
from src.feature_engineering.trend_features import create_trend_features

from src.prediction.model_loader import load_prediction_assets


model, encoders, feature_columns = load_prediction_assets()


def build_features(state):
    """
    Recompute all engineered features using the
    same pipeline as model training.
    """

    # ------------------------------------------
    # Entire history (observed + predicted)
    # ------------------------------------------

    history = state.dataframe().copy()

    # ------------------------------------------
    # Recompute engineered features
    # ------------------------------------------

    history = add_time_features(history)

    history = create_lag_features(history)

    history = create_rolling_features(history)

    history = create_trend_features(history)

    # ------------------------------------------
    # Latest month becomes prediction input
    # ------------------------------------------

    row = history.iloc[-1].copy()

    # ------------------------------------------
    # Remove non-model columns
    # ------------------------------------------

    row.drop(
        labels=[
            "target_next_month_rainfall",
            "target_rainfall_category",
            "source",
        ],
        errors="ignore",
        inplace=True,
    )

    # ------------------------------------------
    # Encode categorical columns
    # ------------------------------------------

    for column, encoder in encoders.items():

        if column in row.index:

            try:

                row[column] = encoder.transform(
                    [str(row[column])]
                )[0]

            except ValueError:

                row[column] = -1

    # ------------------------------------------
    # Missing columns
    # ------------------------------------------

    for column in feature_columns:

        if column not in row.index:

            row[column] = 0

    # ------------------------------------------
    # Match training order
    # ------------------------------------------

    row = row[feature_columns]

    return pd.DataFrame([row])