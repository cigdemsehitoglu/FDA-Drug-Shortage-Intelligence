
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "database" / "drug_shortages.db"
QUERY_DIR = BASE_DIR / "sql" / "analysis_queries"

# Available SQL analyses
query_files = sorted(QUERY_DIR.glob("*.sql"))

print("\nAVAILABLE ANALYSES")

for index, file in enumerate(query_files, start=1):
    print(f"{index}. {file.stem}")

# Select analysis
choice = int(input("\nSelect an analysis number: "))

selected_file = query_files[choice - 1]

# Read SQL query
with open(selected_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

title_line = next(
    (line for line in lines if line.strip().startswith("--")),
    "-- UNTITLED ANALYSIS"
)

title = title_line.replace("--", "", 1).strip()

query = "".join(
    line for line in lines
    if not line.strip().startswith("--")
)

# Connect to database
connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

# Execute query
cursor.execute(query)
results = cursor.fetchall()

# Display results
columns = [description[0] for description in cursor.description]

print(f"\n--- {title} ---")
print(f"Total rows: {len(results)}\n")

print(" | ".join(columns))
print("-" * 60)

for row in results:
    print(" | ".join(str(value) for value in row))

connection.close()
