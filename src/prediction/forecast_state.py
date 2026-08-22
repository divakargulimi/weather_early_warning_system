"""
Maintains rainfall history during recursive forecasting.
"""

import pandas as pd


class ForecastState:

    def __init__(self, history_df):

        self.history = (
            history_df
            .sort_values(["year", "month"])
            .reset_index(drop=True)
            .copy()
        )

        # Historical observations
        self.history["source"] = "observed"

    # --------------------------------------------------

    def latest(self):

        return self.history.iloc[-1]

    # --------------------------------------------------

    def last_n_months(self, n=12):

        return self.history.tail(n).copy()

    # --------------------------------------------------

    def append_prediction(
        self,
        year,
        month,
        rainfall):

        row = self.latest().copy()

        # -------------------------
        # Update date
        # -------------------------

        row["year"] = year
        row["month"] = month

        # -------------------------
        # Predicted rainfall
        # -------------------------

        row["monthly_total_rainfall"] = rainfall

    # -------------------------
    # Estimate monthly statistics
    # -------------------------

        days = 30

        row["monthly_avg_rainfall"] = rainfall / days
        row["monthly_max_rainfall"] = rainfall / 4
        row["monthly_min_rainfall"] = 0

        row["rainy_days"] = max(
            1,
            round(rainfall / 12)
        )

        row["wet_day_ratio"] = (
            row["rainy_days"] / days
        )

        row["rainfall_intensity"] = (
            rainfall / row["rainy_days"]
        )

        # -------------------------
        # Mark source
        # -------------------------

        row["source"] = "predicted"

        self.history = pd.concat(
            [
                self.history,
                pd.DataFrame([row])
            ],
            ignore_index=True
        )

    # --------------------------------------------------

    def dataframe(self):

        return self.history.copy()

    # --------------------------------------------------

    def observed(self):

        return self.history[
            self.history["source"] == "observed"
        ]

    # --------------------------------------------------

    def predicted(self):

        return self.history[
            self.history["source"] == "predicted"
        ]

    # --------------------------------------------------

    def __len__(self):

        return len(self.history)