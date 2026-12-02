"""Statistical analysis of the cleaned dataset."""

import pandas as pd

NUMERIC_COLUMNS = ["severity", "victim_age"]


def summary_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Compute descriptive statistics for the numeric columns.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset containing ``severity`` and ``victim_age``.

    Returns
    -------
    pd.DataFrame
        One row per numeric column with columns mean, median, std, min and
        max, rounded to two decimals.
    """
    stats = df[NUMERIC_COLUMNS].agg(["mean", "median", "std", "min", "max"])
    return stats.round(2).T


def frequency_distribution(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Count how often each category occurs in a column.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    column : str
        Name of the categorical column to summarise.

    Returns
    -------
    pd.DataFrame
        Index of categories (most frequent first) with columns ``count``
        and ``percent``.

    Raises
    ------
    KeyError
        If ``column`` is not in the dataset.
    """
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found.")
    counts = df[column].value_counts()
    return pd.DataFrame({"count": counts,
                         "percent": (counts / counts.sum() * 100).round(2)})


def arrest_rate_by_crime(df: pd.DataFrame) -> pd.Series:
    """Compute the percentage of incidents that ended in an arrest.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset with ``crime_type`` and ``arrested`` (Yes/No).

    Returns
    -------
    pd.Series
        Arrest rate (%) per crime type, highest first.
    """
    rate = (df["arrested"].eq("Yes").groupby(df["crime_type"]).mean() * 100)
    return rate.round(2).sort_values(ascending=False)


def monthly_trend(df: pd.DataFrame) -> pd.Series:
    """Count incidents per calendar month.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset containing the derived ``month`` column.

    Returns
    -------
    pd.Series
        Number of incidents indexed by month (``YYYY-MM``).
    """
    return df.groupby("month").size()


def district_crime_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Cross-tabulate districts against crime types.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset with ``district`` and ``crime_type``.

    Returns
    -------
    pd.DataFrame
        Incident counts with districts as rows and crime types as columns.
    """
    return pd.crosstab(df["district"], df["crime_type"])
