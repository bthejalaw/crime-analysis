"""End-to-end pipeline: load -> clean -> analyse -> visualise -> report."""

from pathlib import Path

from crime_analysis import analysis, loader, preprocess, visualize


def build_report(df, clean_report: dict) -> str:
    """Create a text summary report of the analysis."""
    stats = analysis.summary_statistics(df)
    top = analysis.frequency_distribution(df, "crime_type")
    arrest = analysis.arrest_rate_by_crime(df)
    district = analysis.frequency_distribution(df, "district")
    lines = [
        "CRIME AND PUBLIC SAFETY ANALYSIS - SUMMARY REPORT",
        "=" * 50,
        f"Records before cleaning : {clean_report['rows_before']}",
        f"Records after cleaning  : {clean_report['rows_after']}",
        f"Duplicates removed      : {clean_report['duplicates_removed']}",
        f"Invalid dates removed   : {clean_report['invalid_dates_removed']}",
        f"Missing values handled  : {clean_report['missing_before']}",
        "",
        "Summary statistics:", stats.to_string(), "",
        "Crime type distribution:", top.to_string(), "",
        "District distribution:", district.to_string(), "",
        "Arrest rate by crime type (%):", arrest.to_string(), "",
        f"Most common crime : {top.index[0]}",
        f"Highest arrest rate: {arrest.index[0]} ({arrest.iloc[0]}%)",
    ]
    return "\n".join(lines)


def run_pipeline(input_path: str, output_dir: str = "outputs") -> dict:
    """Run the full analysis and save all results.

    Parameters
    ----------
    input_path : str
        CSV/JSON dataset path.
    output_dir : str
        Folder for the processed CSV, charts and report.

    Returns
    -------
    dict
        Paths of generated files and the cleaning report.
    """
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    raw = loader.load_data(input_path)
    clean, clean_report = preprocess.clean_data(raw)

    processed_path = out / "processed_data.csv"
    clean.to_csv(processed_path, index=False)
    charts = visualize.generate_all_charts(clean, out)

    report_path = out / "summary_report.txt"
    report_path.write_text(build_report(clean, clean_report), encoding="utf-8")

    return {"processed": processed_path, "charts": charts,
            "report": report_path, "cleaning": clean_report}
