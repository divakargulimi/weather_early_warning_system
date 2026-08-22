"""
Recursive rainfall forecasting.
"""

import pandas as pd

from src.prediction.history_loader import get_history
from src.prediction.forecast_state import ForecastState
from src.prediction.feature_builder import build_features
from src.prediction.predictor import RainfallPredictor


class RecursiveForecaster:

    def __init__(self):

        self.predictor = RainfallPredictor()

    # --------------------------------------------------

    def forecast(
        self,
        location_id,
        start_year,
        start_month,
        horizon=12,
    ):

        history = get_history(location_id)

        state = ForecastState(history)

        predictions = []

        year = start_year
        month = start_month

        for _ in range(horizon):

            # -----------------------------------
            # Build model features
            # -----------------------------------

            features = build_features(state)

            # -----------------------------------
            # Predict rainfall
            # -----------------------------------

            rainfall = self.predictor.predict(features)

            # -----------------------------------
            # Save prediction
            # -----------------------------------

            predictions.append({

                "year": year,
                "month": month,
                "predicted_rainfall": rainfall,

            })

            # -----------------------------------
            # Update forecast history
            # -----------------------------------

            state.append_prediction(
                year,
                month,
                rainfall,
            )

            # -----------------------------------
            # Next month
            # -----------------------------------

            month += 1

            if month > 12:

                month = 1
                year += 1

        return pd.DataFrame(predictions)