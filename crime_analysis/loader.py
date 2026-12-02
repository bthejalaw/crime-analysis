"""Data input: read CSV or JSON files."""

from pathlib import Path

import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """Read a dataset from a CSV or JSON file.

    Parameters
    ----------
    path : str
        Path to a ``.csv`` or ``.json`` file.

    Returns
    -------
    pd.DataFrame
        The raw dataset.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the extension is unsupported or the file is empty.
    """
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"Dataset not found: {file}")

    suffix = file.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(file)
    elif suffix == ".json":
        df = pd.read_json(file)
    else:
        raise ValueError(f"Unsupported file type '{suffix}'. Use CSV or JSON.")

    if df.empty:
        raise ValueError("Dataset is empty.")
    return df
