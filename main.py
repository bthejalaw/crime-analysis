"""Command-line entry point.

Examples
--------
    python main.py                      # generate simulated data and analyse
    python main.py --input my_data.csv  # analyse your own CSV/JSON file
"""

import argparse
import logging
import sys
from pathlib import Path

from crime_analysis.data_generator import save_dataset
from crime_analysis.pipeline import run_pipeline

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.getLogger("matplotlib").setLevel(logging.WARNING)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Crime and Public Safety Data Analysis")
    parser.add_argument("--input", default="data/crime_data.csv",
                        help="CSV/JSON dataset (default: data/crime_data.csv)")
    parser.add_argument("--output", default="outputs",
                        help="Output directory (default: outputs)")
    parser.add_argument("--seed", type=int, default=42,
                        help="Seed for the simulated dataset")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if not Path(args.input).exists():
            logging.info("Dataset not found - generating simulated data.")
            save_dataset(args.input, seed=args.seed)
        result = run_pipeline(args.input, args.output)
    except (FileNotFoundError, ValueError) as err:
        logging.error("%s", err)
        return 1

    logging.info("Processed data : %s", result["processed"])
    logging.info("Report         : %s", result["report"])
    for chart in result["charts"]:
        logging.info("Chart          : %s", chart)
    print(result["report"].read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
