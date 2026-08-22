"""
Exports processed datasets.
"""

from pathlib import Path


def export_parquet(df, output_path):
    """
    Save dataset as parquet.
    """

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        output_path,
        index=False
    )

    print(f"\nSaved : {output_path}")