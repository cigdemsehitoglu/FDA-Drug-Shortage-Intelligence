"""Command-line entry point for building the SQLite database."""

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from .database import build_database
except ImportError:  # pragma: no cover - exercised by direct script execution.
    from database import build_database

BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_CSV = BASE_DIR / "data" / "processed" / "drug_shortages_cleaned.csv"
DEFAULT_DATABASE = BASE_DIR / "database" / "drug_shortages.db"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build the SQLite database from the cleaned FDA shortage CSV."
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_CSV)
    parser.add_argument("--database", type=Path, default=DEFAULT_DATABASE)
    args = parser.parse_args()

    result = build_database(args.input, args.database)
    print("SQLite database created and validated")
    print(f"Records imported: {result['row_count']:,}")
    print(f"Database: {result['database_path']}")
    print(f"Source SHA-256: {result['source_sha256']}")


if __name__ == "__main__":
    main()
