
import json
import pandas as pd

# Define the JSON file path
file_path = "data/raw/extracted/drug-shortages-0001-of-0001.json"

# Load the JSON file
with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

# Convert records into a DataFrame
df = pd.DataFrame(data["results"])

# 1. Dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print("Rows and columns:", df.shape)

# 2. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 3. Dataset information
print("\n--- DATASET INFORMATION ---")
df.info()

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isna().sum().sort_values(ascending=False))

# 5. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
# Check duplicate records, excluding the nested openfda column
# Check duplicates using a unique record identifier
duplicate_count = df["package_ndc"].duplicated().sum()

print("Duplicate package NDC values:", duplicate_count)
# Analyze shortage status
print("\n--- SHORTAGE STATUS ---")
print(df["status"].value_counts())

# Analyze update types
print("\n--- UPDATE TYPES ---")
print(df["update_type"].value_counts())

# Analyze top manufacturers
print("\n--- TOP 10 MANUFACTURERS ---")
print(df["company_name"].value_counts().head(10))

# Analyze top generic drugs
print("\n--- TOP 10 GENERIC DRUGS ---")
print(df["generic_name"].value_counts().head(10))

print("Duplicate rows:", duplicate_count)
# Analyze shortage status
print("\n--- SHORTAGE STATUS ---")
print(df["status"].value_counts())

# Analyze update types
print("\n--- UPDATE TYPES ---")
print(df["update_type"].value_counts())

# Analyze top manufacturers
print("\n--- TOP 10 MANUFACTURERS ---")
print(df["company_name"].value_counts().head(10))

# Analyze top generic drugs
print("\n--- TOP 10 GENERIC DRUGS ---")
print(df["generic_name"].value_counts().head(10))

# Analyze therapeutic categories
print("\n--- TOP THERAPEUTIC CATEGORIES ---")

category_counts = df["therapeutic_category"].explode().value_counts()

print(category_counts.head(15))

# Analyze date columns
print("\n--- DATE COLUMN ANALYSIS ---")

date_columns = [
    "initial_posting_date",
    "update_date",
    "discontinued_date",
    "change_date"
]

for column in date_columns:
    print(f"\n{column}")
    print(df[column].head())
    # Convert date columns to datetime
date_columns = [
    "initial_posting_date",
    "update_date",
    "discontinued_date",
    "change_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        format="%m/%d/%Y",
        errors="coerce"
    )

# Display converted date data types
print("\n--- CONVERTED DATE DATA TYPES ---")
print(df[date_columns].dtypes)

# Display sample dates
print("\n--- CONVERTED DATE VALUES ---")
print(df[date_columns].head())
# Analyze date ranges
print("\n--- DATE RANGE ANALYSIS ---")

print(
    "Earliest posting date:",
    df["initial_posting_date"].min()
)

print(
    "Latest posting date:",
    df["initial_posting_date"].max()
)

print(
    "Earliest update date:",
    df["update_date"].min()
)

print(
    "Latest update date:",
    df["update_date"].max()
)
# Analyze shortage records by year
print("\n--- SHORTAGE RECORDS BY YEAR ---")

df["posting_year"] = df["initial_posting_date"].dt.year

yearly_counts = df["posting_year"].value_counts().sort_index()

print(yearly_counts)
# Validate yearly record counts
print("\n--- YEARLY COUNT VALIDATION ---")

print("Total records in dataset:", len(df))
print("Total records across years:", yearly_counts.sum())
# Analyze missing value percentages
print("\n--- MISSING VALUE PERCENTAGES ---")

missing_percentages = (
    df.isna().mean() * 100
).sort_values(ascending=False)

print(missing_percentages.round(2))
# Inspect duplicate package NDC records
print("\n--- DUPLICATE PACKAGE NDC INSPECTION ---")

duplicate_records = df[
    df["package_ndc"].duplicated(keep=False)
]

print(
    duplicate_records[
        [
            "package_ndc",
            "generic_name",
            "company_name",
            "status",
            "update_type",
            "initial_posting_date",
            "update_date"
        ]
    ].sort_values("package_ndc").head(20))
    # Inspect exact duplicate records
print("\n--- EXACT DUPLICATE RECORD INSPECTION ---")

# Inspect duplicate records using comparable columns
print("\n--- DUPLICATE RECORD INSPECTION ---")

comparable_columns = df.drop(
    columns=["openfda", "therapeutic_category"]
)

duplicate_mask = comparable_columns.duplicated(keep=False)

exact_duplicates = df[duplicate_mask]

print("Number of rows involved in duplicates:")
print(len(exact_duplicates))

print("\nDuplicate records:")
print(exact_duplicates[
    [
        "package_ndc",
        "generic_name",
        "company_name",
        "status",
        "update_type",
        "initial_posting_date",
        "update_date"
    ]
].head(20))

print("Number of rows involved in exact duplicates:")
print(len(exact_duplicates))

print("\nExact duplicate records:")
print(exact_duplicates[
    [
        "package_ndc",
        "generic_name",
        "company_name",
        "status",
        "update_type",
        "initial_posting_date",
        "update_date"
    ]
].head(20))
# Compare excluded columns in duplicate records
print("\n--- DUPLICATE NESTED FIELD COMPARISON ---")

print(
    df.loc[
        exact_duplicates.index,
        ["openfda", "therapeutic_category"]
    ].to_string()
)
# Remove exact duplicate records
# Remove exact duplicate records

comparable_columns = df.drop(
    columns=["openfda", "therapeutic_category"]
)

duplicate_mask = comparable_columns.duplicated(keep="first")

df_clean = df.loc[~duplicate_mask].copy()

print("\n--- DUPLICATE CLEANING ---")
print("Original records:", len(df))
print("Cleaned records:", len(df_clean))
print("Removed records:", len(df) - len(df_clean))

print("\n--- DUPLICATE CLEANING ---")
print("Original records:", len(df))
print("Cleaned records:", len(df_clean))
print("Removed records:", len(df) - len(df_clean))
# Save cleaned data

output_path = "data/processed/drug_shortages_cleaned.csv"

df_clean.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully.")
print("File:", output_path)
# Verify saved dataset

df_check = pd.read_csv(output_path)

print("\n--- SAVED DATA VALIDATION ---")
print("Saved file rows:", len(df_check))
print("Saved file columns:", len(df_check.columns))
print("File exists and can be read:", True)