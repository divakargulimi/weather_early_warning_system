"""
Complete Rainfall Data Pipeline
"""

from pathlib import Path

from src.data_pipeline.loader import load_all_files
from src.data_pipeline.validator import validate_dataset
from src.data_pipeline.cleaner import clean_dataset
from src.data_pipeline.merger import merge_datasets
from src.data_pipeline.exporter import export_parquet


OUTPUT = Path("data/processed/rainfall_master.parquet")


def run_pipeline():

    datasets = load_all_files()

    cleaned = []

    for i, df in enumerate(datasets, start=1):

        print("\n" + "=" * 70)
        print(f"Processing Dataset {i}")
        print("=" * 70)

        validate_dataset(df)

        df = clean_dataset(df)

        cleaned.append(df)

    master_df = merge_datasets(cleaned)

    export_parquet(master_df, OUTPUT)

    print("\nPipeline Completed Successfully.")

    return master_df


if __name__ == "__main__":

    run_pipeline()