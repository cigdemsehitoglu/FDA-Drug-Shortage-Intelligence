import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "database" / "drug_shortages.db"
OUTPUT_DIR = BASE_DIR / "reports" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# Load data from SQLite
df = pd.read_sql_query("SELECT * FROM drug_shortages", conn)

conn.close()

plt.rcParams["figure.figsize"] = (11, 7)
plt.rcParams["font.size"] = 10


# 1. Shortage Status Distribution
status_counts = df["status"].fillna("Not reported").value_counts()

fig, ax = plt.subplots()
status_counts.plot(kind="pie", autopct="%1.1f%%", ax=ax)
ax.set_title("FDA Drug Shortage Status Distribution")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "01_status_distribution.png", dpi=300)
plt.close()


# 2. Dosage Form Distribution
dosage_counts = (
    df["dosage_form"]
    .fillna("Not reported")
    .value_counts()
    .head(10)
    .sort_values()
)

fig, ax = plt.subplots()
dosage_counts.plot(kind="barh", ax=ax)
ax.set_title("Top 10 Dosage Forms in FDA Shortage Records")
ax.set_xlabel("Number of Records")
ax.set_ylabel("Dosage Form")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "02_dosage_form_distribution.png", dpi=300)
plt.close()


# 3. Top 10 Manufacturers
manufacturer_counts = (
    df["company_name"]
    .fillna("Not reported")
    .value_counts()
    .head(10)
    .sort_values()
)

fig, ax = plt.subplots()
manufacturer_counts.plot(kind="barh", ax=ax)
ax.set_title("Top 10 Manufacturers by Shortage Records")
ax.set_xlabel("Number of Records")
ax.set_ylabel("Manufacturer")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "03_top_manufacturers.png", dpi=300)
plt.close()


# 4. Yearly Shortage Trend
yearly_counts = (
    df["posting_year"]
    .dropna()
    .astype(int)
    .value_counts()
    .sort_index()
)

fig, ax = plt.subplots()
yearly_counts.plot(kind="line", marker="o", ax=ax)
ax.set_title("FDA Drug Shortage Records by Initial Posting Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Records")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "04_yearly_shortage_trend.png", dpi=300)
plt.close()


print("VISUALIZATION COMPLETED")
print("Total records:", len(df))
print("Charts saved to:", OUTPUT_DIR)
print("Files created:")

for file in sorted(OUTPUT_DIR.glob("*.png")):
    print("-", file.name)

# 5. Therapeutic Category Distribution
import ast

category_counts = {}

for value in df["therapeutic_category"].dropna():
    try:
        categories = ast.literal_eval(value) if isinstance(value, str) else value
        if isinstance(categories, list):
            for category in categories:
                category_counts[category] = category_counts.get(category, 0) + 1
    except (ValueError, SyntaxError):
        continue

category_series = pd.Series(category_counts).sort_values().tail(12)

fig, ax = plt.subplots()
category_series.plot(kind="barh", ax=ax)
ax.set_title("Top 12 Therapeutic Categories in FDA Shortage Records")
ax.set_xlabel("Number of Records")
ax.set_ylabel("Therapeutic Category")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "05_therapeutic_category_distribution.png", dpi=300)
plt.close()


# 6. Shortage Reason Distribution
reason_counts = (
    df["shortage_reason"]
    .fillna("Not reported")
    .replace("", "Not reported")
    .value_counts()
    .sort_values()
)

fig, ax = plt.subplots()
reason_counts.plot(kind="barh", ax=ax)
ax.set_title("FDA Drug Shortage Reasons")
ax.set_xlabel("Number of Records")
ax.set_ylabel("Shortage Reason")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "06_shortage_reason_distribution.png", dpi=300)
plt.close()


# 7. Yearly Status Trend
yearly_status = (
    df.dropna(subset=["posting_year"])
    .pivot_table(
        index="posting_year",
        columns="status",
        values="generic_name",
        aggfunc="count",
        fill_value=0
    )
    .sort_index()
)

fig, ax = plt.subplots()
yearly_status.plot(kind="line", marker="o", ax=ax)
ax.set_title("FDA Drug Shortage Status by Initial Posting Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Records")
ax.legend(title="Status")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "07_yearly_status_trend.png", dpi=300)
plt.close()
