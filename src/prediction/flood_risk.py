"""
Flood Risk Assessment Module
"""

import pandas as pd


class FloodRiskAnalyzer:

    def __init__(self):

        pass

    # --------------------------------------------------

    def calculate_score(
        self,
        rainfall,
        canal_distance,
        embankment_distance,
    ):

        score = 0

        # ----------------------------------------
        # Rainfall Contribution (60 Marks)
        # ----------------------------------------

        if rainfall >= 400:
            score += 60

        elif rainfall >= 300:
            score += 50

        elif rainfall >= 200:
            score += 40

        elif rainfall >= 100:
            score += 25

        elif rainfall >= 50:
            score += 10

        # ----------------------------------------
        # Canal Distance (25 Marks)
        # ----------------------------------------

        if canal_distance <= 250:
            score += 25

        elif canal_distance <= 500:
            score += 20

        elif canal_distance <= 1000:
            score += 15

        elif canal_distance <= 5000:
            score += 8

        # ----------------------------------------
        # Embankment Distance (15 Marks)
        # ----------------------------------------

        if embankment_distance <= 500:
            score += 15

        elif embankment_distance <= 1000:
            score += 10

        elif embankment_distance <= 5000:
            score += 5

        return min(score, 100)

    # --------------------------------------------------

    def risk_level(self, score):

        if score >= 80:
            return "Extreme"

        elif score >= 60:
            return "High"

        elif score >= 40:
            return "Moderate"

        else:
            return "Low"

    # --------------------------------------------------

    def warning_message(self, level):

        warnings = {

            "Low":
                "No immediate flood threat.",

            "Moderate":
                "Localized flooding possible.",

            "High":
                "Flooding likely. Stay alert.",

            "Extreme":
                "Severe flood warning. Immediate action advised."

        }

        return warnings[level]

    # --------------------------------------------------

    def analyze(
        self,
        forecast_df,
        location_info,
    ):

        results = []

        canal_distance = location_info["distance_to_canal_m"]

        embankment_distance = location_info["distance_to_embankment_m"]

        for _, row in forecast_df.iterrows():

            score = self.calculate_score(

                rainfall=row["predicted_rainfall"],

                canal_distance=canal_distance,

                embankment_distance=embankment_distance,

            )

            level = self.risk_level(score)

            results.append({

                "year": row["year"],

                "month": row["month"],

                "predicted_rainfall": row["predicted_rainfall"],

                "risk_score": score,

                "risk_level": level,

                "warning": self.warning_message(level)

            })

        return pd.DataFrame(results)