"""Matplotlib visualisations (saved as PNG files)."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # no GUI needed; works in scripts and tests
import matplotlib.pyplot as plt  # noqa: E402

from crime_analysis import analysis  # noqa: E402


def _save(fig, out_dir: Path, name: str) -> Path:
    """Tighten layout, save the figure as PNG, close it and return its path."""
    path = Path(out_dir) / name
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_crime_type_counts(df, out_dir):
    """Draw a bar chart of incidents per crime type.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Folder where the PNG file is saved.

    Returns
    -------
    Path
        Location of the saved chart.
    """
    freq = analysis.frequency_distribution(df, "crime_type")
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(freq.index, freq["count"], color="#3b6ea5")
    ax.set(title="Incidents by Crime Type", xlabel="Crime type",
           ylabel="Incidents")
    ax.tick_params(axis="x", rotation=35)
    return _save(fig, out_dir, "crime_type_counts.png")


def plot_monthly_trend(df, out_dir):
    """Draw a line chart of incidents per month.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Folder where the PNG file is saved.

    Returns
    -------
    Path
        Location of the saved chart.
    """
    trend = analysis.monthly_trend(df)
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(trend.index, trend.values, marker="o", color="#c0392b")
    ax.set(title="Monthly Crime Trend", xlabel="Month", ylabel="Incidents")
    ax.tick_params(axis="x", rotation=90)
    return _save(fig, out_dir, "monthly_trend.png")


def plot_victim_age_histogram(df, out_dir):
    """Draw a histogram of victim ages.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Folder where the PNG file is saved.

    Returns
    -------
    Path
        Location of the saved chart.
    """
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist(df["victim_age"], bins=15, color="#2e8b57", edgecolor="white")
    ax.set(title="Victim Age Distribution", xlabel="Age", ylabel="Frequency")
    return _save(fig, out_dir, "victim_age_hist.png")


def plot_arrest_rate(df, out_dir):
    """Draw a horizontal bar chart of arrest rate per crime type.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Folder where the PNG file is saved.

    Returns
    -------
    Path
        Location of the saved chart.
    """
    rate = analysis.arrest_rate_by_crime(df).sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(rate.index, rate.values, color="#8e44ad")
    ax.set(title="Arrest Rate by Crime Type", xlabel="Arrest rate (%)")
    return _save(fig, out_dir, "arrest_rate.png")


def plot_district_heatmap(df, out_dir):
    """Draw a heatmap of incident counts by district and crime type.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Folder where the PNG file is saved.

    Returns
    -------
    Path
        Location of the saved chart.
    """
    matrix = analysis.district_crime_matrix(df)
    fig, ax = plt.subplots(figsize=(9, 5))
    im = ax.imshow(matrix.values, cmap="YlOrRd")
    ax.set_xticks(range(len(matrix.columns)), matrix.columns, rotation=35)
    ax.set_yticks(range(len(matrix.index)), matrix.index)
    ax.set_title("Crime Hotspots: District vs Crime Type")
    fig.colorbar(im, ax=ax, label="Incidents")
    return _save(fig, out_dir, "district_heatmap.png")


def generate_all_charts(df, out_dir):
    """Create all charts and save them to the output folder.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataset.
    out_dir : str or Path
        Output folder (created if it does not exist).

    Returns
    -------
    list[Path]
        Paths of the five saved charts.
    """
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    return [
        plot_crime_type_counts(df, out_dir),
        plot_monthly_trend(df, out_dir),
        plot_victim_age_histogram(df, out_dir),
        plot_arrest_rate(df, out_dir),
        plot_district_heatmap(df, out_dir),
    ]
