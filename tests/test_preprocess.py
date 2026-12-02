"""Tests for crime_analysis.preprocess."""

import numpy as np
import pandas as pd
import pytest

from crime_analysis.preprocess import clean_data


def make_df():
    return pd.DataFrame({
        "date": ["2023-01-05", "2023-02-10", "2023-02-10", "bad-date"],
        "district": ["north ", "South", "South", "East"],
        "crime_type": ["THEFT", "Assault", "Assault", "Fraud"],
        "severity": [3, 4, 4, 2],
        "time_of_day": ["Night", "Evening", "Evening", "Morning"],
        "victim_age": [25, np.nan, np.nan, "unknown"],
        "weapon_used": ["No", "Yes", "Yes", "No"],
        "arrested": ["Yes", "No", "No", "No"],
    })


def test_valid_input_is_standardised():
    clean, _ = clean_data(make_df())
    assert "North" in clean["district"].values
    assert "Theft" in clean["crime_type"].values


def test_missing_values_are_filled():
    clean, report = clean_data(make_df())
    assert clean["victim_age"].isna().sum() == 0
    assert "victim_age" in report["missing_before"]


def test_duplicates_removed():
    _, report = clean_data(make_df())
    assert report["duplicates_removed"] == 1


def test_invalid_dates_dropped():
    clean, report = clean_data(make_df())
    assert report["invalid_dates_removed"] == 1
    assert pd.api.types.is_datetime64_any_dtype(clean["date"])


def test_missing_required_column_raises():
    with pytest.raises(ValueError):
        clean_data(make_df().drop(columns=["severity"]))
