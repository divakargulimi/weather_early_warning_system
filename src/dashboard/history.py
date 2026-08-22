"""
history.py

Historical rainfall analysis utilities.

This module provides helper functions for the History Dashboard.
"""

from __future__ import annotations

import pandas as pd

from src.prediction.history_loader import get_history


class HistoryDashboard:
    """
    Handles historical rainfall analytics for one location.
    """

    def __init__(self, location_id):

        self.location_id = location_id

        self.history = (
            get_history(location_id)
            .sort_values(["year", "month"])
            .reset_index(drop=True)
        )

    # --------------------------------------------------

    def get_history(self):

        return self.history.copy()

    # --------------------------------------------------

    def statistics(self):

        rainfall = self.history["monthly_total_rainfall"]

        return {

            "years": int(
                self.history["year"].nunique()
            ),

            "months": int(
                len(self.history)
            ),

            "average_rainfall": float(
                rainfall.mean()
            ),

            "maximum_rainfall": float(
                rainfall.max()
            ),

            "minimum_rainfall": float(
                rainfall.min()
            ),

            "median_rainfall": float(
                rainfall.median()
            ),

            "std_rainfall": float(
                rainfall.std()
            ),

            "total_rainfall": float(
                rainfall.sum()
            )

        }

    # --------------------------------------------------

    def yearly_summary(self):

        yearly = (

            self.history

            .groupby("year", as_index=False)

            .agg(

                total_rainfall=(
                    "monthly_total_rainfall",
                    "sum"
                ),

                average_rainfall=(
                    "monthly_total_rainfall",
                    "mean"
                ),

                rainy_days=(
                    "rainy_days",
                    "sum"
                )

            )

        )

        return yearly

    # --------------------------------------------------

    def monthly_summary(self):

        monthly = (

            self.history

            .groupby("month", as_index=False)

            .agg(

                average_rainfall=(
                    "monthly_total_rainfall",
                    "mean"
                ),

                maximum_rainfall=(
                    "monthly_total_rainfall",
                    "max"
                ),

                minimum_rainfall=(
                    "monthly_total_rainfall",
                    "min"
                )

            )

        )

        return monthly

    # --------------------------------------------------

    def seasonal_summary(self):

        if "season" not in self.history.columns:

            return pd.DataFrame()

        seasonal = (

            self.history

            .groupby("season", as_index=False)

            .agg(

                average_rainfall=(
                    "monthly_total_rainfall",
                    "mean"
                ),

                total_rainfall=(
                    "monthly_total_rainfall",
                    "sum"
                )

            )

        )

        return seasonal

    # --------------------------------------------------

    def rainfall_distribution(self):

        return self.history[
            "monthly_total_rainfall"
        ]

    # --------------------------------------------------

    def top_rainfall_months(self, n=10):

        return (

            self.history

            .sort_values(
                "monthly_total_rainfall",
                ascending=False
            )

            .head(n)

            .reset_index(drop=True)

        )

    # --------------------------------------------------

    def export_csv(self):

        return self.history.to_csv(
            index=False
        )

    # --------------------------------------------------

    def available_years(self):

        return sorted(

            self.history["year"]

            .unique()

            .tolist()

        )

    # --------------------------------------------------

    def filter_year(self, year):

        return (

            self.history

            .loc[
                self.history["year"] == year
            ]

            .copy()

        )


# ======================================================
# Testing
# ======================================================

if __name__ == "__main__":

    from src.prediction.history_loader import get_all_locations

    locations = get_all_locations()

    sample = locations.iloc[0]["location_id"]

    dashboard = HistoryDashboard(sample)

    print("=" * 60)

    print("Statistics")

    print("=" * 60)

    print(dashboard.statistics())

    print()

    print("=" * 60)

    print("Yearly Summary")

    print("=" * 60)

    print(dashboard.yearly_summary().head())

    print()

    print("=" * 60)

    print("Monthly Summary")

    print("=" * 60)

    print(dashboard.monthly_summary())

    print()

    print("=" * 60)

    print("Top Rainfall Months")

    print("=" * 60)

    print(dashboard.top_rainfall_months())