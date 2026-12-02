#!/usr/bin/env bash
# Creates the Git history for this project: an initial commit on `main`,
# 9 feature commits on a `dev` branch, then a merge commit into `main`.
# Run ONCE from the project folder, after setting your Git identity:
#   git config --global user.name  "Your Name"
#   git config --global user.email "you@example.com"
set -e

git init -b main
git add .gitignore requirements.txt pytest.ini README.md
git commit -m "Initial commit: project setup, requirements and README"

git checkout -b dev

git add crime_analysis/__init__.py crime_analysis/data_generator.py data
git commit -m "Add simulated crime dataset generator and sample dataset"

git add crime_analysis/loader.py
git commit -m "Add CSV/JSON data loader with error handling"

git add crime_analysis/preprocess.py
git commit -m "Add preprocessing: duplicates, missing values, type fixes"

git add crime_analysis/analysis.py
git commit -m "Add summary statistics and frequency analysis"

git add crime_analysis/visualize.py
git commit -m "Add Matplotlib visualisations"

git add crime_analysis/pipeline.py main.py
git commit -m "Add pipeline and command-line entry point"

git add tests
git commit -m "Add pytest unit tests (valid, missing and invalid inputs)"

git add notebooks outputs
git commit -m "Add Jupyter notebook and sample outputs"

git add docs setup_git.sh
git commit -m "Add design document, data ethics, testing notes and diagram"

git checkout main
git merge --no-ff dev -m "Merge dev into main"

git status --short
git log --oneline --graph --all
