#!/usr/bin/env python3

import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame.

    Args:
        path: Path to the CSV file to load.

    Returns:
        pd.DataFrame: DataFrame with the first column as index and
            column names converted to integers.
    """
    df = pd.read_csv(path, index_col=0)
    df.columns.name = "year"
    df.columns = df.columns.astype(int)
    shape = df.shape
    print(f"Loading dataset of dimensions {shape}")

    return df
