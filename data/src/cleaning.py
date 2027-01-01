"""Reusable cleaning helpers for the FDA openFDA drug-shortage export."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

DATE_COLUMNS = (
    "initial_posting_date",
    "update_date",
    "discontinued_date",
    "change_date",
)
REQUIRED_COLUMNS = {
    "initial_posting_date",
    "package_ndc",
    "generic_name",
    "status",
}


def load_source_records(path: str | Path) -> pd.DataFrame:
    """Load the ``results`` array from an openFDA JSON response."""
    source_path = Path(path)
    with source_path.open("r", encoding="utf-8") as source_file:
        payload = json.load(source_file)

    records = payload.get("results") if isinstance(payload, dict) else None
    if not isinstance(records, list):
        raise ValueError("The source JSON must contain a 'results' array.")

    frame = pd.DataFrame.from_records(records)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(
            "The source data is missing required columns: "
            + ", ".join(sorted(missing))
        )
    return frame


def _canonical_value(value: Any) -> Any:
    """Convert nested and missing values into stable JSON-compatible values."""
    if isinstance(value, dict):
        return {str(key): _canonical_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_canonical_value(item) for item in value]
    if value is None:
        return None

    try:
        missing = pd.isna(value)
        if isinstance(missing, bool) and missing:
            return None
        # numpy.bool_ is not a builtin bool; its scalar result can still be
        # safely converted without treating list-like objects as missing.
        if type(missing).__name__ == "bool_" and bool(missing):
            return None
    except (TypeError, ValueError):
        pass

    if hasattr(value, "isoformat") and callable(value.isoformat):
        return value.isoformat()
    if hasattr(value, "item") and callable(value.item):
        try:
            return value.item()
        except (ValueError, TypeError):
            pass
    return value


def remove_exact_duplicates(frame: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Remove rows identical across *all* source columns, including nested data.

    ``package_ndc`` is not used as a unique key: one package identifier can
    occur in multiple FDA shortage records. Source row order is preserved.
    """
    if frame.empty:
        return frame.copy(), 0

    signatures = []
    columns = list(frame.columns)
    for row in frame.itertuples(index=False, name=None):
        canonical = {
            column: _canonical_value(value)
            for column, value in zip(columns, row)
        }
        signatures.append(
            json.dumps(
                canonical,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
                default=str,
            )
        )

    duplicate_mask = pd.Series(signatures, index=frame.index).duplicated(
        keep="first"
    )
    cleaned = frame.loc[~duplicate_mask].copy()
    return cleaned, int(duplicate_mask.sum())


def prepare_shortage_records(
    records: pd.DataFrame,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Parse FDA dates, add posting year, and remove exact duplicate rows."""
    if not isinstance(records, pd.DataFrame):
        raise TypeError("records must be a pandas DataFrame")

    missing = REQUIRED_COLUMNS.difference(records.columns)
    if missing:
        raise ValueError(
            "The source data is missing required columns: "
            + ", ".join(sorted(missing))
        )

    cleaned = records.copy(deep=True)
    invalid_dates: dict[str, int] = {}
    for column in DATE_COLUMNS:
        if column not in cleaned.columns:
            continue
        raw_values = cleaned[column]
        parsed = pd.to_datetime(
            raw_values,
            format="%m/%d/%Y",
            errors="coerce",
        )
        has_value = raw_values.notna() & raw_values.astype(str).str.strip().ne("")
        invalid_dates[column] = int((has_value & parsed.isna()).sum())
        cleaned[column] = parsed

    source_rows = len(cleaned)
    cleaned, duplicates_removed = remove_exact_duplicates(cleaned)
    posting_dates = pd.to_datetime(
        cleaned["initial_posting_date"], errors="coerce"
    )
    cleaned["posting_year"] = posting_dates.dt.year.astype("Int64")

    metrics = {
        "source_rows": source_rows,
        "cleaned_rows": len(cleaned),
        "exact_duplicates_removed": duplicates_removed,
        "invalid_dates": invalid_dates,
    }
    return cleaned, metrics
