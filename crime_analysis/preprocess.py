"""Data preprocessing: types, duplicates, missing values, consistency."""

import pandas as pd

REQUIRED_COLUMNS = ["date", "district", "crime_type", "severity",
                    "time_of_day", "victim_age", "weapon_used", "arrested"]
CATEGORICAL_COLUMNS = ["district", "crime_type", "time_of_day",
                       "weapon_used", "arrested"]


def validate_columns(df: pd.DataFrame) -> None:
    """Raise ValueError if any required column is missing."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def clean_data(df: pd.DataFrame):
    """Clean the raw dataset.

    Steps: validate columns, remove duplicates, fix data types, standardise
    text, and handle missing values (median for numbers, 'Unknown' for
    categories, drop rows with unparseable dates).

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataset.

    Returns
    -------
    tuple[pd.DataFrame, dict]
        The cleaned dataset and a dictionary summarising what was changed.
    """
    validate_columns(df)
    df = df.copy()
    report = {"rows_before": len(df)}

    before = len(df)
    df = df.drop_duplicates()
    report["duplicates_removed"] = before - len(df)

    # inconsistent data types -> coerce; invalid values become NaN
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ["severity", "victim_age"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    before = len(df)
    df = df.dropna(subset=["date"])
    report["invalid_dates_removed"] = before - len(df)

    # inconsistent text
    for col in CATEGORICAL_COLUMNS:
        df[col] = df[col].astype("string").str.strip().str.title()

    report["missing_before"] = {k: int(v) for k, v in
                                df.isna().sum().items() if v > 0}

    for col in ["severity", "victim_age"]:
        df[col] = df[col].fillna(df[col].median())
    df["severity"] = df["severity"].round().astype(int)
    df["victim_age"] = df["victim_age"].round().astype(int)
    for col in CATEGORICAL_COLUMNS:
        df[col] = df[col].fillna("Unknown").astype(str)

    df["month"] = df["date"].dt.to_period("M").astype(str)
    report["rows_after"] = len(df)
    return df.reset_index(drop=True), report
