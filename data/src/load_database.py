
import ast
import sqlite3
import json
import pandas as pd

# Load cleaned CSV data
csv_path = "data/processed/drug_shortages_cleaned.csv"
df = pd.read_csv(csv_path)


def convert_nested_values(value):
    if isinstance(value, str):
        value = value.strip()

        if value.startswith("[") or value.startswith("{"):
            try:
                value = ast.literal_eval(value)
            except (ValueError, SyntaxError):
                return value

    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)

    return value


# Connect to SQLite database
database_path = "database/drug_shortages.db"
connection = sqlite3.connect(database_path)

# Create SQL table and insert records
df.to_sql(
    "drug_shortages",
    connection,
    if_exists="replace",
    index=False
)

print("Data successfully imported into SQLite.")
print("Records imported:", len(df))
print("Table name: drug_shortages")

# Close database connection
# Verify imported records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM drug_shortages")

record_count = cursor.fetchone()[0]

print("\n--- DATABASE VALIDATION ---")
print("Total records in database:", record_count)

connection.close()
connection.close()
