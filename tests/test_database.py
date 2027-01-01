import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from data.src.database import build_database, serialize_nested_value


class DatabaseBuilderTests(unittest.TestCase):
    def _write_csv(self, path: Path, records=None):
        if records is None:
            records = [
                {
                    "initial_posting_date": "2026-01-02",
                    "package_ndc": "12345-678-90",
                    "generic_name": "Drug A",
                    "company_name": "Example Pharma",
                    "status": "Current",
                    "openfda": "{'route': ['ORAL'], 'rxcui': ['123']} ",
                    "therapeutic_category": "['Cardiovascular']",
                },
                {
                    "initial_posting_date": "2025-02-03",
                    "package_ndc": "22222-333-44",
                    "generic_name": "Drug B",
                    "company_name": "Another Pharma",
                    "status": "Resolved",
                    "openfda": '{"route": ["INTRAVENOUS"]}',
                    "therapeutic_category": "[]",
                },
            ]
        pd.DataFrame(records).to_csv(path, index=False)

    def test_nested_python_literals_are_stored_as_json(self):
        converted = serialize_nested_value("{'route': ['ORAL']}")
        self.assertEqual(json.loads(converted), {"route": ["ORAL"]})
        self.assertEqual(
            json.loads(serialize_nested_value("['Cardiovascular']")),
            ["Cardiovascular"],
        )

    def test_database_build_has_metadata_indexes_and_valid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "cleaned.csv"
            database = root / "nested" / "shortages.db"
            self._write_csv(source)

            result = build_database(source, database)

            self.assertEqual(result["row_count"], 2)
            connection = sqlite3.connect(database)
            try:
                count = connection.execute(
                    "SELECT COUNT(*) FROM drug_shortages"
                ).fetchone()[0]
                self.assertEqual(count, 2)
                nested = connection.execute(
                    "SELECT openfda FROM drug_shortages WHERE generic_name = 'Drug A'"
                ).fetchone()[0]
                self.assertEqual(json.loads(nested)["route"], ["ORAL"])
                metadata = dict(
                    connection.execute("SELECT key, value FROM pipeline_metadata")
                )
                self.assertEqual(metadata["row_count"], "2")
                self.assertEqual(metadata["source_sha256"], result["source_sha256"])
                indexes = {
                    row[1]
                    for row in connection.execute("PRAGMA index_list(drug_shortages)")
                }
                self.assertIn("idx_drug_shortages_status", indexes)
                self.assertIn("idx_drug_shortages_drug_status", indexes)
                self.assertEqual(
                    connection.execute("PRAGMA integrity_check").fetchone()[0], "ok"
                )
            finally:
                connection.close()

    def test_failed_build_does_not_replace_existing_database(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "invalid.csv"
            database = root / "shortages.db"
            connection = sqlite3.connect(database)
            connection.execute("CREATE TABLE keep_me (value TEXT)")
            connection.execute("INSERT INTO keep_me VALUES ('unchanged')")
            connection.commit()
            connection.close()
            self._write_csv(source, [{"status": "Current"}])

            with self.assertRaisesRegex(ValueError, "missing required columns"):
                build_database(source, database)

            connection = sqlite3.connect(database)
            try:
                value = connection.execute("SELECT value FROM keep_me").fetchone()[0]
                self.assertEqual(value, "unchanged")
            finally:
                connection.close()

    def test_missing_input_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                build_database(
                    Path(directory) / "missing.csv",
                    Path(directory) / "db.sqlite",
                )


if __name__ == "__main__":
    unittest.main()
