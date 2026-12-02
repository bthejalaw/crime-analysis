# Software Design Document

## 1. Problem statement, objectives, scope
**Problem:** Analysts need a repeatable way to turn raw crime-incident records into clean data, statistics, charts and a report.
**Objectives:** load -> clean -> analyse -> visualise -> report, with tests and version control.
**Scope:** single-machine command-line tool for CSV/JSON files; no web UI or live data feed.

## 2. Requirements
**Functional:** read CSV/JSON; handle missing values, duplicates, wrong types; compute summary statistics and frequency distributions; generate at least 3 charts; save processed data, charts and report.
**Non-functional:** reproducible (seeded), modular, PEP 8, documented, tested, runs in under 10 seconds on a laptop, clear error messages.

## 3. SDLC stages applied
| Stage | What was done |
|---|---|
| Requirements | Analysed assignment, listed functional/non-functional needs |
| Design | Split into loader, preprocess, analysis, visualize, pipeline modules |
| Implementation | Python, pandas, NumPy, Matplotlib on a `dev` branch |
| Testing | 13 pytest tests (valid, missing and invalid inputs) |
| Deployment | GitHub repo, requirements.txt, README, venv instructions |

## 4. Architecture / data flow
![System architecture and data flow](workflow_diagram.png)

Text version:
```
CSV/JSON -> loader -> preprocess -> analysis -> visualize -> outputs/
                                        \-> report (summary_report.txt)
              main.py (CLI) calls pipeline.run_pipeline()
```

## 5. Technical specifications
- Language: Python 3.10+
- Libraries: NumPy, pandas, Matplotlib, pytest, Jupyter
- Input: CSV/JSON with columns date, district, crime_type, severity, time_of_day, victim_age, weapon_used, arrested
- Output: processed_data.csv, 5 PNG charts, summary_report.txt
