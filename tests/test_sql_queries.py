import sqlite3
import tempfile
import unittest
from pathlib import Path

from data.src.run_analysis import discover_queries, execute_query, find_query

BASE_DIR = Path(__file__).resolve().parents[1]
QUERY_DIR = BASE_DIR / "sql" / "analysis_queries"


class SqlAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "shortages.db"
        connection = sqlite3.connect(self.database)
        connection.execute(
            """CREATE TABLE drug_shortages (
                update_type TEXT,
                initial_posting_date TEXT,
                package_ndc TEXT,
                generic_name TEXT,
                company_name TEXT,
                availability TEXT,
                dosage_form TEXT,
                therapeutic_category TEXT,
                status TEXT,
                shortage_reason TEXT
            )"""
        )
        connection.executemany(
            """INSERT INTO drug_shortages (
                update_type, initial_posting_date, package_ndc, generic_name,
                company_name, availability, dosage_form, therapeutic_category,
                status, shortage_reason
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            [
                ("Reverified", "2026-01-10", "11111-111-11", "Drug A", "Maker One", "Unavailable", "Injection", "['Oncology']", "Current", "Demand increase for the drug"),
                ("New", "2026-02-10", "11111-111-12", "Drug A", "Maker Two", "Available", "Injection", "['Oncology']", "Current", "Other"),
                ("Reverified", "2024-03-10", "22222-222-21", "Drug B", "Maker One", "Available", "Tablet", "['Cardiology']", "Resolved", None),
                ("New", "2023-04-10", "33333-333-31", "Drug C", "Maker Three", "Unavailable", "Capsule", "['Neurology']", "To Be Discontinued", "Shortage of an active ingredient"),
                ("Reverified", "2023-05-10", "33333-333-32", "Drug C", "Maker Three", "Unavailable", "Capsule", "['Neurology']", "Current", "Demand increase for the drug"),
                ("New", "2026-03-10", "11111-111-13", "Drug A", "Maker Three", "Unavailable", "Injection", "['Oncology']", "Current", "Other"),
                ("Reverified", "2026-04-10", "11111-111-14", "Drug A", "Maker Four", "Available", "Injection", "['Oncology']", "Current", "Other"),
                ("New", "2026-05-10", "11111-111-15", "Drug A", "Maker Five", "Available", "Injection", "['Oncology']", "Current", "Other"),
            ],
        )
        connection.commit()
        connection.close()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_all_repository_sql_queries_execute(self):
        queries = discover_queries(QUERY_DIR)
        self.assertEqual(len(queries), 20)
        for query_file in queries:
            with self.subTest(query=query_file.name):
                columns, rows = execute_query(self.database, query_file)
                self.assertTrue(columns)
                self.assertIsInstance(rows, list)

    def test_hhi_query_returns_record_based_concentration(self):
        query = find_query(QUERY_DIR, "drug_manufacturer_concentration_index")
        columns, rows = execute_query(self.database, query)
        self.assertIn("record_concentration_index", columns)
        self.assertTrue(rows)

    def test_unknown_query_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown query"):
            find_query(QUERY_DIR, "../../outside")

    def test_execution_is_read_only(self):
        destructive = Path(self.temp_dir.name) / "delete.sql"
        destructive.write_text("DELETE FROM drug_shortages;", encoding="utf-8")
        with self.assertRaises(sqlite3.OperationalError):
            execute_query(self.database, destructive)
        connection = sqlite3.connect(self.database)
        try:
            count = connection.execute("SELECT COUNT(*) FROM drug_shortages").fetchone()[0]
            self.assertEqual(count, 8)
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
