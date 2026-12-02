"""Tests for crime_analysis.analysis and the full pipeline."""

import pytest

from crime_analysis import analysis
from crime_analysis.data_generator import generate_crime_data, save_dataset
from crime_analysis.pipeline import run_pipeline
from crime_analysis.preprocess import clean_data


@pytest.fixture()
def clean_df():
    return clean_data(generate_crime_data(300, seed=1))[0]


def test_summary_statistics_columns(clean_df):
    stats = analysis.summary_statistics(clean_df)
    assert list(stats.columns) == ["mean", "median", "std", "min", "max"]
    assert stats.loc["severity", "min"] >= 1


def test_frequency_percent_sums_to_100(clean_df):
    freq = analysis.frequency_distribution(clean_df, "crime_type")
    assert freq["percent"].sum() == pytest.approx(100, abs=0.1)


def test_frequency_invalid_column_raises(clean_df):
    with pytest.raises(KeyError):
        analysis.frequency_distribution(clean_df, "nope")


def test_generator_is_reproducible():
    a = generate_crime_data(100, seed=7)
    b = generate_crime_data(100, seed=7)
    assert a.equals(b)


def test_pipeline_creates_outputs(tmp_path):
    data = save_dataset(str(tmp_path / "d.csv"), n_records=250)
    result = run_pipeline(str(data), str(tmp_path / "out"))
    assert result["processed"].exists()
    assert result["report"].exists()
    assert len(result["charts"]) >= 3
    assert all(c.exists() for c in result["charts"])
