"""Prepare the raw FDA drug-shortage JSON export as a cleaned CSV."""

from __future__ import annotations

import argparse
from pathlib import Path

try:  # Supports both direct script execution and package imports.
    from .cleaning import load_source_records, prepare_shortage_records
except ImportError:  # pragma: no cover - exercised by the documented CLI.
    from cleaning import load_source_records, prepare_shortage_records

BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = BASE_DIR / "data" / "raw" / "extracted" / "drug-shortages-0001-of-0001.json"
DEFAULT_OUTPUT = BASE_DIR / "data" / "processed" / "drug_shortages_cleaned.csv"


def run(input_path: str | Path = DEFAULT_INPUT, output_path: str | Path = DEFAULT_OUTPUT) -> dict:
    """Run the cleaning step and return a compact quality summary."""
    records = load_source_records(input_path)
    cleaned, metrics = prepare_shortage_records(records)

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(destination, index=False)

    print("FDA drug-shortage data preparation completed")
    print(f"Source rows: {metrics['source_rows']:,}")
    print(f"Cleaned rows: {metrics['cleaned_rows']:,}")
    print(f"Exact duplicate rows removed: {metrics['exact_duplicates_removed']:,}")
    print(f"Invalid date values: {sum(metrics['invalid_dates'].values()):,}")
    print(f"Output: {destination}")
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Clean an openFDA drug-shortage JSON export."
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    run(args.input, args.output)


if __name__ == "__main__":
    main()
