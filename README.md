
# FDA Drug Shortage Intelligence

An exploratory data analysis project using FDA drug shortage records to investigate shortage status, drug categories, manufacturer patterns, dosage forms, and reported shortage reasons.

## Project Overview

Drug shortages are an important challenge for healthcare systems. Understanding shortage records can help identify patterns across medicines, manufacturers, dosage forms, and time periods.

This project analyzes data from the FDA openFDA Drug Shortages API using Python, SQL, and SQLite.

The dataset contains **1,599 records** after data cleaning. The analysis focuses on identifying trends and patterns in FDA drug shortage records.

The project includes data collection, data cleaning, database development, SQL-based analysis, and analytical reporting.

## Dataset

The dataset was collected from the FDA openFDA Drug Shortages API.

### Dataset Information

| Attribute | Description |
|---|---|
| Data Source | FDA openFDA Drug Shortages API |
| Total Records | 1,599 |
| Total Columns | 20 |
| Database | SQLite |
| File Format | CSV |
| Data Cleaning | Python |
| Analysis | SQL |

### Main Data Fields

The dataset includes the following fields:

- `generic_name`: Generic drug name
- `company_name`: Manufacturer or company name
- `status`: FDA shortage record status
- `initial_posting_date`: Initial posting date
- `update_date`: Latest update date
- `dosage_form`: Drug dosage form
- `therapeutic_category`: Therapeutic classification
- `shortage_reason`: Reported reason for shortage
- `availability`: Product availability information
- `package_ndc`: National Drug Code package identifier

### Data Preparation

The raw FDA data was processed using Python before being loaded into an SQLite database.

Data preparation included:

- Removing exact duplicate records
- Handling missing values
- Processing nested JSON fields
- Preparing a cleaned CSV dataset
- Loading the cleaned records into SQLite

## Tools & Technologies

The following tools and technologies were used in this project:

| Tool / Technology | Purpose |
|---|---|
| Python | Data collection and preprocessing |
| Pandas | Data manipulation and cleaning |
| SQLite | Relational database management |
| SQL | Data querying and analysis |
| Visual Studio Code | Development environment |
| Git & GitHub | Version control and project sharing |
| FDA openFDA API | Data source |

## Project Structure

```text
FDA-Drug-Shortage-Intelligence/
|-- data/
|   |-- raw/
|   |   |-- extracted/
|   |   |   `-- drug-shortages-0001-of-0001.json
|   |   |-- data_download_record.docx
|   |   `-- drug-shortages-0001-of-0001.json.zip
|   |-- processed/
|   |   `-- drug_shortages_cleaned.csv
|   `-- src/
|       |-- load_data.py
|       |-- load_database.py
|       |-- run_analysis.py
|       `-- create_visualizations.py
|-- database/
|   `-- drug_shortages.db
|-- reports/
|   |-- analysis_findings.md
|   |-- data_dictionary.md
|   |-- data_dictionary.xlsx
|   `-- figures/
|       |-- 01_status_distribution.png
|       |-- 02_dosage_form_distribution.png
|       |-- 03_top_manufacturers.png
|       |-- 04_yearly_shortage_trend.png
|       |-- 05_therapeutic_category_distribution.png
|       |-- 06_shortage_reason_distribution.png
|       `-- 07_yearly_status_trend.png
|-- sql/
|   `-- analysis_queries/ (20 SQL files)
`-- README.md
```
## SQL Analysis

A total of 20 SQL analyses were developed to explore patterns in FDA drug shortage records.

The analyses include:

1. Current records by drug
2. Current records by manufacturer
3. Current drug and manufacturer counts
4. Current drug and manufacturer details
5. Current percentage by dosage form
6. Current percentage by drug
7. Current percentage by manufacturer
8. Demand increase by year
9. Dosage form distribution
10. Drug manufacturer concentration index
11. Manufacturer concentration by drug
12. Resolved records by manufacturer
13. Resolved records by year
14. Shortage reason distribution
15. Status distribution by dosage form
16. Status distribution by manufacturer
17. Overall status distribution
18. Top drugs by shortage record count
19. Top manufacturers by shortage record count
20. Yearly status trend

### Analytical Focus

The SQL analysis explores:

- Shortage status distribution
- Drug and manufacturer patterns
- Dosage form comparisons
- Reported shortage reasons
- Yearly posting trends
- Manufacturer-level record concentration

## Key Findings

The analysis revealed several important patterns in FDA drug shortage records:

1. **Current Shortage Records:** 1,115 records (69.7%) were classified as Current.

2. **Dosage Form Distribution:** Injection products represented approximately 62% of all records, making them the most frequently recorded dosage form.

3. **Manufacturer Representation:** The top 15 manufacturers accounted for approximately 58.5% of all shortage records.

4. **Missing Shortage Reasons:** Shortage reasons were not reported in 71.5% of the records, limiting the ability to identify underlying causes.

5. **Frequently Recorded Drugs:** Lisdexamfetamine Dimesylate Capsule had the highest number of records, with 90 entries.

6. **Manufacturer Concentration:** Some drugs showed relatively high concentrations of records among a small number of manufacturers.

7. **Yearly Trends:** 2023 had 345 records, the highest annual total among completed years in the dataset.

8. **Status Differences:** Current, Resolved, and To Be Discontinued distributions varied across manufacturers and dosage forms.

### Important Note

These findings describe FDA shortage records. They should not be interpreted as direct measurements of market share, actual inventory levels, manufacturing capacity, or patient impact.

## Limitations

Several limitations should be considered when interpreting the results:

- **Missing Information:** Shortage reasons were not reported in 71.5% of records.
- **Record Counts:** The number of FDA records does not represent actual market share, production volume, or available inventory.
- **Manufacturer Naming:** Different company name variations may affect manufacturer-level comparisons.
- **Status Changes:** FDA shortage statuses may change over time. The dataset represents the status information available at the time of data collection.
- **Incomplete Year:** The 2026 dataset does not represent a complete calendar year.
- **Shortage Resolution:** A Resolved status does not necessarily confirm that every product presentation is available in the market.
- **Concentration Analysis:** The manufacturer concentration index is based on record counts, not actual manufacturing capacity or market share.

These limitations mean that the findings should be interpreted as exploratory patterns in FDA records rather than definitive measurements of drug supply conditions.

## Conclusion

This project demonstrates how Python, SQL, and SQLite can be used to collect, clean, organize, and analyze public healthcare data.

By examining 1,599 FDA drug shortage records, the project identified patterns in shortage statuses, dosage forms, manufacturers, reported reasons, and yearly posting trends.

The analysis provides an exploratory view of drug shortage records and highlights areas that may require further investigation.

Future improvements could include:
- Incorporating additional FDA data updates.
- Developing interactive data visualizations.
- Exploring manufacturer and drug-level trends over time.
- Integrating additional supply-chain data sources.

---

**Data Source:** [FDA openFDA Drug Shortages API](https://api.fda.gov/drug/shortages.json)

**Project Type:** Data Analysis Portfolio Project

## About the Author

**Ayse Cigdem Sehitoglu**

With an educational and professional background in Pharmacy and a diploma in Web Coding and Development, I am interested in the intersection of healthcare, technology, and data.

My multidisciplinary background combines pharmaceutical domain knowledge with software development and data analysis skills. Through this project, I apply Python, SQL, and SQLite to explore patterns in FDA drug shortage records and investigate data-driven insights in the pharmaceutical sector.

## Data Visualizations

The project includes seven visualizations generated using Python, Pandas, Matplotlib, and SQLite.

### 1. Shortage Status Distribution

![Shortage Status Distribution](reports/figures/01_status_distribution.png)

### 2. Dosage Form Distribution

![Dosage Form Distribution](reports/figures/02_dosage_form_distribution.png)

### 3. Top 10 Manufacturers

![Top 10 Manufacturers](reports/figures/03_top_manufacturers.png)

### 4. Yearly Shortage Trend

![Yearly Shortage Trend](reports/figures/04_yearly_shortage_trend.png)

### 5. Therapeutic Category Distribution

![Therapeutic Category Distribution](reports/figures/05_therapeutic_category_distribution.png)

### 6. Shortage Reason Distribution

![Shortage Reason Distribution](reports/figures/06_shortage_reason_distribution.png)

### 7. Yearly Status Trend

![Yearly Status Trend](reports/figures/07_yearly_status_trend.png)



## Reproducible local workflow

The repository includes a saved FDA openFDA JSON snapshot. The scripts below
rebuild the cleaned CSV and SQLite database from that snapshot; they do not
silently download a newer snapshot from the FDA API.

Install the project dependencies:

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

Run the data preparation and database steps from the repository root:

\`\`\`bash
python data/src/load_data.py
python data/src/load_database.py
\`\`\`

List the available SQL analyses, or run one directly without an interactive prompt:

\`\`\`bash
python data/src/run_analysis.py --list
python data/src/run_analysis.py --query status_distribution
\`\`\`

Run the automated checks:

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

The SQL runner opens the database in query-only mode. Nested FDA fields such as
\`openfda\` and \`therapeutic_category\` are stored as JSON text in SQLite, and the
database build records the input CSV hash and row count in \`pipeline_metadata\`.

**Data interpretation:** this project counts FDA shortage presentation records.
Record counts and record-based concentration metrics are not measurements of
market share, on-hand inventory, manufacturing capacity, or patient impact.
