"""Build a validated SQLite database from the cleaned FDA shortage CSV."""

from __future__ import annotations

import ast
import hashlib
import json
import os
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

TABLE_NAME = "drug_shortages"
SCHEMA_VERSION = "1"
REQUIRED_COLUMNS = {
    "initial_posting_date",
    "package_ndc",
    "generic_name",
    "company_name",
    "status",
}
NESTED_COLUMNS = {"openfda", "therapeutic_category"}


def _is_missing(value: Any) -> bool:
    if value is None:
        return True
    try:
        missing = pd.isna(value)
        return bool(missing) if isinstance(missing, bool) or type(missing).__name__ == "bool_" else False
    except (TypeError, ValueError):
        return False


def serialize_nested_value(value: Any) -> Any:
    """Store dict/list values as JSON text rather than Python repr strings."""
    if _is_missing(value):
        return None
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)

    if isinstance(value, str):
        candidate = value.strip()
        if candidate.startswith(("[", "{")):
            parsed = None
            try:
                parsed = json.loads(candidate)
            except json.JSONDecodeError:
                try:
                    parsed = ast.literal_eval(candidate)
                except (ValueError, SyntaxError):
                    return value
            if isinstance(parsed, (dict, list, tuple)):
                return json.dumps(parsed, ensure_ascii=False, sort_keys=True)
    return value


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source_file:
        for chunk in iter(lambda: source_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_database(
    source_csv: str | Path,
    database_path: str | Path,
) -> dict[str, Any]:
    """Create and validate a SQLite database, replacing the target atomically."""
    source = Path(source_csv)
    destination = Path(database_path)
    if not source.is_file():
        raise FileNotFoundError(f"Cleaned CSV not found: {source}")

    frame = pd.read_csv(source)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(
            "Cleaned CSV is missing required columns: "
            + ", ".join(sorted(missing))
        )
    if frame.empty:
        raise ValueError("Cleaned CSV contains no records.")

    for column in frame.columns:
        frame[column] = frame[column].map(serialize_nested_value)

    destination.parent.mkdir(parents=True, exist_ok=True)
    temp_handle = tempfile.NamedTemporaryFile(
        prefix=f".{destination.name}.",
        suffix=".tmp",
        dir=destination.parent,
        delete=False,
    )
    temporary_path = Path(temp_handle.name)
    temp_handle.close()

    source_hash = _sha256(source)
    loaded_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    row_count = len(frame)

    try:
        connection = sqlite3.connect(temporary_path)
        try:
            frame.to_sql(TABLE_NAME, connection, if_exists="fail", index=False)
            with connection:
                connection.execute(
                    f"CREATE INDEX idx_{TABLE_NAME}_status ON {TABLE_NAME}(status)"
                )
                connection.execute(
                    f"CREATE INDEX idx_{TABLE_NAME}_drug_status "
                    f"ON {TABLE_NAME}(generic_name, status)"
                )
                connection.execute(
                    f"CREATE INDEX idx_{TABLE_NAME}_manufacturer_status "
                    f"ON {TABLE_NAME}(company_name, status)"
                )
                connection.execute(
                    f"CREATE INDEX idx_{TABLE_NAME}_posting_date "
                    f"ON {TABLE_NAME}(initial_posting_date)"
                )
                connection.execute(
                    "CREATE TABLE pipeline_metadata ("
                    "key TEXT PRIMARY KEY, value TEXT NOT NULL)"
                )
                connection.executemany(
                    "INSERT INTO pipeline_metadata (key, value) VALUES (?, ?)",
                    [
                        ("schema_version", SCHEMA_VERSION),
                        ("source_file", source.name),
                        ("source_sha256", source_hash),
                        ("row_count", str(row_count)),
                        ("loaded_at_utc", loaded_at),
                    ],
                )

            actual_count = connection.execute(
                f"SELECT COUNT(*) FROM {TABLE_NAME}"
            ).fetchone()[0]
            if actual_count != row_count:
                raise RuntimeError(
                    f"SQLite row-count mismatch: expected {row_count}, got {actual_count}"
                )

            for column in NESTED_COLUMNS.intersection(frame.columns):
                value = connection.execute(
                    f"SELECT {column} FROM {TABLE_NAME} "
                    f"WHERE {column} IS NOT NULL LIMIT 1"
                ).fetchone()
                if value is not None:
                    try:
                        json.loads(value[0])
                    except (TypeError, json.JSONDecodeError) as exc:
                        raise RuntimeError(
                            f"Nested column '{column}' contains invalid JSON."
                        ) from exc

            integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
            if integrity != "ok":
                raise RuntimeError(f"SQLite integrity check failed: {integrity}")
        finally:
            connection.close()

        os.replace(temporary_path, destination)
    except Exception:
        temporary_path.unlink(missing_ok=True)
        raise

    return {
        "database_path": str(destination),
        "row_count": row_count,
        "source_sha256": source_hash,
        "loaded_at_utc": loaded_at,
        "schema_version": SCHEMA_VERSION,
    }
