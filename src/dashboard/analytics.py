"""

Analytics engine for Weather Early Warning System.

Provides district, mandal, seasonal and GIS analytics.
"""

from pathlib import Path

import pandas as pd


DATASET = Path("data/processed/final_ml_dataset.parquet")


class AnalyticsDashboard:

    def __init__(self):

        self.df = pd.read_parquet(DATASET)

    # ============================================================
    # Overall Dataset Summary
    # ============================================================

    def dataset_summary(self):

        return {

            "rows": len(self.df),

            "locations": self.df["location_id"].nunique(),

            "districts": self.df["district"].nunique(),

            "mandals": self.df["mandal"].nunique(),

            "year_start": int(self.df["year"].min()),

            "year_end": int(self.df["year"].max())

        }

    # ============================================================
    # District Summary
    # ============================================================

    def district_summary(self):

        return (

            self.df

            .groupby("district", as_index=False)

            .agg(

                Average_Rainfall=("monthly_total_rainfall", "mean"),

                Maximum_Rainfall=("monthly_total_rainfall", "max"),

                Rainy_Days=("rainy_days", "mean"),

                Locations=("location_id", "nunique")

            )

            .sort_values(

                "Average_Rainfall",

                ascending=False

            )

        )

    # ============================================================
    # Mandal Summary
    # ============================================================

    def mandal_summary(self):

        return (

            self.df

            .groupby(

                ["district", "mandal"],

                as_index=False

            )

            .agg(

                Average_Rainfall=("monthly_total_rainfall", "mean"),

                Maximum_Rainfall=("monthly_total_rainfall", "max"),

                Locations=("location_id", "nunique")

            )

        )

    # ============================================================
    # Monthly Summary
    # ============================================================

    def monthly_summary(self):

        return (

            self.df

            .groupby("month", as_index=False)

            .agg(

                Average_Rainfall=(

                    "monthly_total_rainfall",

                    "mean"

                ),

                Maximum_Rainfall=(

                    "monthly_total_rainfall",

                    "max"

                )

            )

        )

    # ============================================================
    # Seasonal Summary
    # ============================================================

    def seasonal_summary(self):

        if "season" not in self.df.columns:

            return pd.DataFrame()

        return (

            self.df

            .groupby("season", as_index=False)

            .agg(

                Average_Rainfall=(

                    "monthly_total_rainfall",

                    "mean"

                ),

                Total_Rainfall=(

                    "monthly_total_rainfall",

                    "sum"

                )

            )

        )

    # ============================================================
    # Top Rainfall Locations
    # ============================================================

    def top_locations(self, n=20):

        return (

            self.df

            .groupby(

                [

                    "district",

                    "mandal",

                    "observation_location"

                ],

                as_index=False

            )

            .agg(

                Average_Rainfall=(

                    "monthly_total_rainfall",

                    "mean"

                )

            )

            .sort_values(

                "Average_Rainfall",

                ascending=False

            )

            .head(n)

        )

    # ============================================================
    # Canal Statistics
    # ============================================================

    def canal_statistics(self):

        if "canal_type" not in self.df.columns:

            return pd.DataFrame()

        return (

            self.df

            .groupby(

                "canal_type",

                as_index=False

            )

            .size()

            .rename(

                columns={"size": "Count"}

            )

        )

    # ============================================================
    # Embankment Statistics
    # ============================================================

    def embankment_statistics(self):

        if "embankment_distance_band" not in self.df.columns:

            return pd.DataFrame()

        return (

            self.df

            .groupby(

                "embankment_distance_band",

                as_index=False

            )

            .size()

            .rename(

                columns={"size": "Count"}

            )

        )

    # ============================================================
    # Rainfall Distribution
    # ============================================================

    def rainfall_distribution(self):

        return self.df["monthly_total_rainfall"]

    # ============================================================
    # Correlation Matrix
    # ============================================================

    def correlation_matrix(self):

        numeric = self.df.select_dtypes(

            include="number"

        )

        return numeric.corr()

    # ============================================================
    # Missing Values
    # ============================================================

    def missing_values(self):

        return (

            self.df

            .isna()

            .sum()

            .sort_values(

                ascending=False

            )

        )

    # ============================================================
    # Dataset Download
    # ============================================================

    def export_csv(self):

        return self.df.to_csv(index=False)