"""Generate a reproducible, simulated crime incident dataset.

The data is synthetic (no real individuals), so it carries no privacy or
licensing concerns. Deliberate defects (missing values, duplicates, mixed
types, inconsistent text) are injected to demonstrate preprocessing.
"""

from pathlib import Path

import numpy as np
import pandas as pd

CRIME_TYPES = ["Theft", "Burglary", "Assault", "Robbery", "Fraud",
               "Vandalism", "Vehicle Theft", "Cybercrime"]
DISTRICTS = ["Central", "North", "South", "East", "West"]
TIMES_OF_DAY = ["Morning", "Afternoon", "Evening", "Night"]


def generate_crime_data(n_records: int = 1000, seed: int = 42) -> pd.DataFrame:
    """Create a simulated crime dataset.

    Parameters
    ----------
    n_records : int
        Number of base records (a few duplicates are added on top).
    seed : int
        Random seed so results are reproducible.

    Returns
    -------
    pd.DataFrame
        Dataset with 9 attributes and injected data-quality issues.
    """
    rng = np.random.default_rng(seed)

    dates = pd.to_datetime("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 730, n_records), unit="D")
    crime = rng.choice(CRIME_TYPES, n_records,
                       p=[.22, .12, .14, .08, .14, .10, .10, .10])
    severity = np.clip(rng.normal(3, 1.1, n_records).round(), 1, 5).astype(int)

    df = pd.DataFrame({
        "incident_id": np.arange(1, n_records + 1),
        "date": dates.strftime("%Y-%m-%d"),
        "district": rng.choice(DISTRICTS, n_records),
        "crime_type": crime,
        "severity": severity,
        "time_of_day": rng.choice(TIMES_OF_DAY, n_records,
                                  p=[.15, .25, .30, .30]),
        "victim_age": np.clip(rng.normal(34, 14, n_records), 5, 90)
        .round().astype(int).astype(object),
        "weapon_used": rng.choice(["Yes", "No"], n_records, p=[.18, .82]),
        "arrested": rng.choice(["Yes", "No"], n_records, p=[.35, .65]),
    })

    # --- inject data-quality problems ---
    n = n_records
    df.loc[rng.choice(n, int(n * .04), replace=False), "victim_age"] = np.nan
    idx = rng.choice(n, int(n * .02), replace=False)
    df.loc[idx, "victim_age"] = "unknown"
    df.loc[rng.choice(n, int(n * .03), replace=False), "district"] = np.nan
    df.loc[rng.choice(n, int(n * .02), replace=False), "date"] = "invalid"
    idx = rng.choice(n, int(n * .05), replace=False)
    df.loc[idx, "crime_type"] = df.loc[idx, "crime_type"].str.upper() + " "
    df = pd.concat([df, df.sample(20, random_state=seed)], ignore_index=True)
    return df


def save_dataset(path: str = "data/crime_data.csv", **kwargs) -> Path:
    """Generate the dataset and save it as CSV; return the file path."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    generate_crime_data(**kwargs).to_csv(out, index=False)
    return out
