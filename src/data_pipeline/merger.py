"""
Merge cleaned rainfall datasets.
"""

import pandas as pd


def merge_datasets(datasets):
    """
    Merge all cleaned datasets.
    """

    print("=" * 60)
    print("Merging Datasets")
    print("=" * 60)

    merged_df = pd.concat(
        datasets,
        ignore_index=True
    )

    print(f"Total Rows    : {len(merged_df):,}")
    print(f"Total Columns : {merged_df.shape[1]}")

    return merged_df