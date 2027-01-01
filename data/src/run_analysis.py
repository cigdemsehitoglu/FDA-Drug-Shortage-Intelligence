"""Safely list and execute the repository's read-only SQL analyses."""

from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path
from typing import Sequence

BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_DATABASE = BASE_DIR / "database" / "drug_shortages.db"
DEFAULT_QUERY_DIR = BASE_DIR / "sql" / "analysis_queries"


def discover_queries(query_dir: str | Path = DEFAULT_QUERY_DIR) -> list[Path]:
    """Return the SQL files available for analysis in deterministic order."""
    directory = Path(query_dir)
    if not directory.is_dir():
        raise FileNotFoundError(f"SQL query directory not found: {directory}")
    return sorted(directory.glob("*.sql"), key=lambda path: path.name.lower())


def find_query(query_dir: str | Path, query_name: str) -> Path:
    """Resolve a query by its filename or stem without accepting arbitrary paths."""
    normalized = query_name[:-4] if query_name.lower().endswith(".sql") else query_name
    for query_file in discover_queries(query_dir):
        if query_file.stem == normalized:
            return query_file
    available = ", ".join(path.stem for path in discover_queries(query_dir))
    raise ValueError(f"Unknown query '{query_name}'. Available queries: {available}")


def execute_query(
    database_path: str | Path,
    query_file: str | Path,
) -> tuple[list[str], list[tuple]]:
    """Execute a SQL file using a query-only SQLite connection."""
    database = Path(database_path)
    sql_path = Path(query_file)
    if not database.is_file():
        raise FileNotFoundError(f"SQLite database not found: {database}")
    if not sql_path.is_file() or sql_path.suffix.lower() != ".sql":
        raise FileNotFoundError(f"SQL query file not found: {sql_path}")

    sql = sql_path.read_text(encoding="utf-8-sig").strip()
    if not sql:
        raise ValueError(f"SQL query file is empty: {sql_path.name}")

    connection = sqlite3.connect(database)
    try:
        connection.execute("PRAGMA query_only = ON")
        cursor = connection.execute(sql)
        if cursor.description is None:
            raise ValueError(f"Query did not return a result set: {sql_path.name}")
        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()
        return columns, rows
    finally:
        connection.close()


def display_results(title: str, columns: Sequence[str], rows: Sequence[Sequence[object]]) -> None:
    print(f"\n--- {title} ---")
    print(f"Total rows: {len(rows)}\n")
    print(" | ".join(columns))
    print("-" * 60)
    for row in rows:
        print(" | ".join("" if value is None else str(value) for value in row))


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run a read-only SQL analysis against the FDA shortage database."
    )
    parser.add_argument("--db", type=Path, default=DEFAULT_DATABASE)
    parser.add_argument("--query", help="SQL query filename or filename stem")
    parser.add_argument("--list", action="store_true", help="List available analyses")
    args = parser.parse_args(argv)

    query_files = discover_queries(DEFAULT_QUERY_DIR)
    if args.list:
        for query_file in query_files:
            print(query_file.stem)
        return 0

    if args.query:
        selected = find_query(DEFAULT_QUERY_DIR, args.query)
    else:
        if not query_files:
            raise RuntimeError(f"No SQL analyses found in {DEFAULT_QUERY_DIR}")
        print("\nAVAILABLE ANALYSES")
        for index, query_file in enumerate(query_files, start=1):
            print(f"{index}. {query_file.stem}")
        raw_choice = input("\nSelect an analysis number: ").strip()
        try:
            choice = int(raw_choice)
        except ValueError as exc:
            raise ValueError("Please enter a valid analysis number.") from exc
        if not 1 <= choice <= len(query_files):
            raise ValueError(f"Choose a number between 1 and {len(query_files)}.")
        selected = query_files[choice - 1]

    columns, rows = execute_query(args.db, selected)
    display_results(selected.stem.replace("_", " ").title(), columns, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
