"""
Complete rainfall prediction pipeline.
"""

from src.prediction.history_loader import get_location
from src.prediction.recursive_forecast import RecursiveForecaster
from src.prediction.flood_risk import FloodRiskAnalyzer


class RainfallPredictionPipeline:

    def __init__(self):

        self.forecaster = RecursiveForecaster()

        self.risk_analyzer = FloodRiskAnalyzer()

    # -------------------------------------------------------

    def predict(
    self,
    location_id,
    start_year,
    start_month,
    horizon=12,
):

    # -------------------------------
    # Forecast
    # -------------------------------

        forecast = self.forecaster.forecast(
            location_id=location_id,
            start_year=start_year,
            start_month=start_month,
            horizon=horizon,
        )

        # -------------------------------
        # Location Information
        # -------------------------------

        location = get_location(location_id)

        # -------------------------------
        # Flood Risk
        # -------------------------------

        risk = self.risk_analyzer.analyze(
            forecast,
            location,
        )

        # -------------------------------
        # Summary Statistics
        # -------------------------------

        summary = {

            "forecast_months": len(forecast),

            "maximum_rainfall": float(
                forecast["predicted_rainfall"].max()
            ),

            "average_rainfall": float(
                forecast["predicted_rainfall"].mean()
            ),

            "minimum_rainfall": float(
                forecast["predicted_rainfall"].min()
            ),

            "highest_risk": risk["risk_level"].max(),

            "maximum_risk_score": int(
                risk["risk_score"].max()
            ),

        }

        return {

            "forecast": forecast,

            "risk": risk,

            "location": location,

            "summary": summary,

        }