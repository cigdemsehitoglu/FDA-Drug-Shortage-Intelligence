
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
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â”‚   â”œâ”€â”€ extracted/
â”‚   â”‚   â”‚   â””â”€â”€ drug-shortages-0001-of-0001.json
â”‚   â”‚   â”œâ”€â”€ data_download_record.docx
â”‚   â”‚   â””â”€â”€ drug-shortages-0001-of-0001.json.zip
â”‚   â”œâ”€â”€ processed/
â”‚   â”‚   â””â”€â”€ drug_shortages_cleaned.csv
â”‚   â””â”€â”€ src/
â”‚       â”œâ”€â”€ load_data.py
â”‚       â”œâ”€â”€ load_database.py
â”‚       â””â”€â”€ run_analysis.py
â”œâ”€â”€ database/
â”‚   â””â”€â”€ drug_shortages.db
â”œâ”€â”€ reports/
â”‚   â”œâ”€â”€ analysis_findings.md
â”‚   â”œâ”€â”€ data_dictionary.md
â”‚   â””â”€â”€ data_dictionary.xlsx
â”œâ”€â”€ sql/
â”‚   â””â”€â”€ analysis_queries/
â”‚       â”œâ”€â”€ current_by_drug.sql
â”‚       â”œâ”€â”€ current_by_manufacturer.sql
â”‚       â”œâ”€â”€ current_drug_manufacturer_count.sql
â”‚       â”œâ”€â”€ current_drug_manufacturer_detail.sql
â”‚       â”œâ”€â”€ current_percentage_by_dosage_form.sql
â”‚       â”œâ”€â”€ current_percentage_by_drug.sql
â”‚       â”œâ”€â”€ current_percentage_by_manufacturer.sql
â”‚       â”œâ”€â”€ demand_increase_by_year.sql
â”‚       â”œâ”€â”€ dosage_form_analysis.sql
â”‚       â”œâ”€â”€ drug_manufacturer_concentration_index.sql
â”‚       â”œâ”€â”€ manufacturer_concentration_by_drug.sql
â”‚       â”œâ”€â”€ resolved_by_manufacturer.sql
â”‚       â”œâ”€â”€ resolved_by_year.sql
â”‚       â”œâ”€â”€ shortage_reason_distribution.sql
â”‚       â”œâ”€â”€ status_by_dosage_form.sql
â”‚       â”œâ”€â”€ status_by_manufacturer.sql
â”‚       â”œâ”€â”€ status_distribution.sql
â”‚       â”œâ”€â”€ top_drugs.sql
â”‚       â”œâ”€â”€ top_manufacturers.sql
â”‚       â””â”€â”€ yearly_status_trend.sql
â””â”€â”€ README.md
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

