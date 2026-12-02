# Crime and Public Safety Data Analysis

A modular Python application that loads a crime-incident dataset, cleans it, computes statistics, draws charts with Matplotlib and writes a summary report.

## Objectives
- Read a CSV/JSON dataset (200+ records, 5+ attributes)
- Handle missing values, duplicates and inconsistent data types
- Compute mean, median, std, min, max and frequency distributions
- Produce 5 charts and a text report in `outputs/`
- Demonstrate testing (pytest), Git workflow and reproducibility

## Features
- Seeded simulated dataset generator (reproducible, no privacy concerns)
- Works with your own CSV/JSON via `--input`
- 13 pytest unit tests
- Jupyter notebook with interpretation

## Project structure
```
crime_analysis/   data_generator.py, loader.py, preprocess.py,
                  analysis.py, visualize.py, pipeline.py
tests/            pytest unit tests
notebooks/        analysis.ipynb
docs/             design_document.md, data_ethics.md, testing.md,
                  test_results.txt, demo_notes.md, workflow_diagram.png
main.py           command-line entry point
```

## Setup (macOS, VS Code terminal)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py                       # generates data/crime_data.csv and runs everything
python main.py --input my_data.csv   # use your own dataset
```
Results are saved in `outputs/`: `processed_data.csv`, `summary_report.txt` and 5 PNG charts (a sample set is committed so you can view them without running anything).

## Run tests
```bash
pytest -v
```

## Git history
The development history (feature commits on `dev`, merged into `main`) is created by `./setup_git.sh`; see `docs/git_steps.md`.

## Notebook
Open `notebooks/analysis.ipynb` in VS Code, select the `venv` kernel and choose **Run All**.

## Reproducing results
The dataset is generated with a fixed seed (`--seed 42` by default), so every run gives identical output.

## Expected input columns
`date, district, crime_type, severity, time_of_day, victim_age, weapon_used, arrested`

## Data ethics
See `docs/data_ethics.md`. The default dataset is fully synthetic.

## Limitation and future work
- Limitation: simulated data does not reflect real crime patterns (for example, arrest rates differ by crime type only through random variation).
- Future work: add real open data (e.g. NCRB / city portals) and a geospatial map.
