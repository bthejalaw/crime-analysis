# Demonstration notes (Question 6)

## 1. How data moves from input to output
1. `python main.py` parses `--input`, `--output`, `--seed`. If the dataset
   does not exist, `data_generator.py` creates a seeded simulated one.
2. `pipeline.run_pipeline()` calls `loader.load_data()` (CSV/JSON, checks for
   missing file, unsupported type, empty data).
3. `preprocess.clean_data()` validates columns, removes duplicates, coerces
   types (bad dates dropped, bad numbers become NaN), standardises text,
   fills missing values (median for numbers, `Unknown` for categories) and
   returns a cleaning report.
4. `analysis.py` computes mean/median/std/min/max, frequency tables, arrest
   rate per crime type, monthly trend and a district x crime matrix.
5. `visualize.py` saves 5 Matplotlib charts; the pipeline saves
   `processed_data.csv` and `summary_report.txt` into `outputs/`.

## 2. Modularity, testing and version control
- **Modular:** one module per job (loader, preprocess, analysis, visualize,
  pipeline) with a thin CLI in `main.py`; each function does one thing and
  has a docstring.
- **Testing:** 13 pytest tests cover valid, missing and invalid inputs per
  module plus one end-to-end test (`docs/testing.md`).
- **Version control:** work was done on a `dev` branch in separate,
  meaningful commits (one per module/feature) and merged into `main`
  (`git log --oneline --graph`).

## 3. Limitation and future improvement
- **Limitation:** the default dataset is simulated, so the findings (for
  example, differences in arrest rates) show the method only and are not real
  crime patterns.
- **Future improvement:** load a real, anonymised open dataset (e.g. from
  data.gov.in or a city portal, with its licence cited) and add a geospatial
  map of incidents.

## Likely questions - short answers
- *Why median for missing numbers?* It is not distorted by outliers such as
  very high ages.
- *Why drop rows with bad dates but fill other gaps?* A date cannot be
  guessed without distorting the monthly trend; district or age can be
  labelled `Unknown` or approximated without losing the row.
- *How is it reproducible?* Fixed random seed (42), pinned minimum versions
  in `requirements.txt`, and a documented venv setup.
