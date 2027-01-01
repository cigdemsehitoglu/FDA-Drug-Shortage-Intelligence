import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from data.src.cleaning import (
    load_source_records,
    prepare_shortage_records,
    remove_exact_duplicates,
)


class CleaningTests(unittest.TestCase):
    def test_only_full_row_duplicates_are_removed(self):
        rows = pd.DataFrame(
            [
                {
                    "package_ndc": "12345-678-90",
                    "generic_name": "Drug A",
                    "status": "Current",
                    "initial_posting_date": "01/02/2026",
                    "therapeutic_category": ["Cardiovascular"],
                    "openfda": {"route": ["ORAL"]},
                },
                {
                    "package_ndc": "12345-678-90",
                    "generic_name": "Drug A",
                    "status": "Current",
                    "initial_posting_date": "01/02/2026",
                    "therapeutic_category": ["Cardiovascular", "Renal"],
                    "openfda": {"route": ["ORAL"]},
                },
                {
                    "package_ndc": "12345-678-90",
                    "generic_name": "Drug A",
                    "status": "Current",
                    "initial_posting_date": "01/02/2026",
                    "therapeutic_category": ["Cardiovascular"],
                    "openfda": {"route": ["ORAL"]},
                },
            ]
        )

        result, removed = remove_exact_duplicates(rows)

        self.assertEqual(len(result), 2)
        self.assertEqual(removed, 1)
        self.assertEqual(
            result.iloc[1]["therapeutic_category"],
            ["Cardiovascular", "Renal"],
        )

    def test_prepare_parses_dates_and_adds_year(self):
        rows = pd.DataFrame(
            {
                "package_ndc": ["11111-111-11", "22222-222-22"],
                "generic_name": ["Drug A", "Drug B"],
                "status": ["Current", "Resolved"],
                "initial_posting_date": ["01/02/2026", "invalid-date"],
                "update_date": ["02/03/2026", None],
            }
        )

        result, metrics = prepare_shortage_records(rows)

        self.assertEqual(
            str(result.iloc[0]["initial_posting_date"].date()), "2026-01-02"
        )
        self.assertEqual(int(result.iloc[0]["posting_year"]), 2026)
        self.assertTrue(pd.isna(result.iloc[1]["posting_year"]))
        self.assertEqual(metrics["invalid_dates"]["initial_posting_date"], 1)

    def test_required_columns_are_enforced(self):
        with self.assertRaisesRegex(ValueError, "required columns"):
            prepare_shortage_records(pd.DataFrame({"status": ["Current"]}))

    def test_json_loader_requires_results_array_and_required_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.json"
            source.write_text(
                json.dumps(
                    {
                        "results": [
                            {
                                "package_ndc": "12345-678-90",
                                "generic_name": "Drug A",
                                "status": "Current",
                                "initial_posting_date": "01/02/2026",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            frame = load_source_records(source)
            self.assertEqual(len(frame), 1)

            source.write_text(json.dumps({"meta": {}}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "results"):
                load_source_records(source)


if __name__ == "__main__":
    unittest.main()
