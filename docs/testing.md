# Unit Testing and Validation

Framework: **pytest** (`pytest.ini` sets `tests/` as the test folder).
Run with `pytest -v`. Latest results: `docs/test_results.txt` (13 passed).

## Test coverage

| Test file | Test | Case type |
|---|---|---|
| test_loader.py | `test_load_valid_csv` | Valid input |
| test_loader.py | `test_load_missing_file_raises` | Invalid input (no file) |
| test_loader.py | `test_load_unsupported_format_raises` | Invalid input (.txt) |
| test_preprocess.py | `test_valid_input_is_standardised` | Valid input (text cleaned) |
| test_preprocess.py | `test_missing_values_are_filled` | Missing values |
| test_preprocess.py | `test_duplicates_removed` | Duplicate records |
| test_preprocess.py | `test_invalid_dates_dropped` | Invalid data / type coercion |
| test_preprocess.py | `test_missing_required_column_raises` | Invalid input (schema) |
| test_analysis.py | `test_summary_statistics_columns` | Valid input |
| test_analysis.py | `test_frequency_percent_sums_to_100` | Valid input |
| test_analysis.py | `test_frequency_invalid_column_raises` | Invalid input |
| test_analysis.py | `test_generator_is_reproducible` | Reproducibility |
| test_analysis.py | `test_pipeline_creates_outputs` | End-to-end check |

## How testing improves reliability
- **Catches regressions:** after any change to the cleaning or analysis code,
  re-running the tests shows immediately whether earlier behaviour broke.
- **Documents expected behaviour:** each test states what a function must do
  with good, missing or invalid data (for example, a missing file must raise
  `FileNotFoundError` rather than crash later).
- **Exercises failure paths:** error handling is only trustworthy if it has
  been triggered on purpose; the tests do this for bad files, bad columns and
  bad values.
- **Supports safe refactoring and collaboration:** the modular design lets each
  module be tested on its own, and the end-to-end test confirms that the
  modules still work together.
