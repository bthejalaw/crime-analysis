"""Tests for crime_analysis.loader."""

import pandas as pd
import pytest

from crime_analysis.loader import load_data


def test_load_valid_csv(tmp_path):
    f = tmp_path / "ok.csv"
    pd.DataFrame({"a": [1, 2], "b": [3, 4]}).to_csv(f, index=False)
    assert load_data(str(f)).shape == (2, 2)


def test_load_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_data("does_not_exist.csv")


def test_load_unsupported_format_raises(tmp_path):
    f = tmp_path / "data.txt"
    f.write_text("hello")
    with pytest.raises(ValueError):
        load_data(str(f))
