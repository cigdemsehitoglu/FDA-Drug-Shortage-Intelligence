
# FDA Drug Shortage Intelligence
## Analysis Findings

**Prepared by:** Ayse Cigdem Sehitoglu  
**Background:** Pharmacy | Web Coding and Development  

**Project:** FDA Drug Shortage Intelligence  
**Data Source:** FDA openFDA Drug Shortages API  
**Analysis Date:** December 9, 2026  
**Dataset Size:** 1,599 records  
**SQL Analyses:** 20

---

## 1. Dataset Overview

The dataset contains 1,599 FDA drug shortage records after removing one exact duplicate.

The analysis covers:
- Drug names
- Manufacturers
- Dosage forms
- Shortage status
- Initial posting dates
- Reported shortage reasons
- Product availability information

The dataset includes records posted between 2012 and December 2026.

## 2. Status Distribution

| Status | Records | Percentage |
|---|---:|---:|
| Current | 1,115 | 69.7% |
| To Be Discontinued | 425 | 26.6% |
| Resolved | 59 | 3.7% |
| **Total** | **1,599** | **100%** |

Current records represent the largest status group.

## 3. Dosage Form Analysis

Injection products account for 992 records, approximately 62% of the dataset.

Tablets account for 319 records, while capsules account for 128 records.

These three dosage forms represent approximately 90% of all records.

## 4. Manufacturer Analysis

The manufacturers with the highest total record counts are:

1. Fresenius Kabi USA, LLC – 183
2. Hospira, Inc. – 178
3. Hikma Pharmaceuticals USA, Inc. – 98
4. Teva Pharmaceuticals USA, Inc. – 83
5. Baxter Healthcare – 72

The top 15 manufacturers account for approximately 58.5% of all records.

These figures represent FDA shortage records, not market share.

## 5. Drug-Level Findings

The most frequently recorded drugs include:

- Lisdexamfetamine Dimesylate Capsule – 90
- Amphetamine salt combination Tablet – 73
- Lidocaine Hydrochloride Injection – 65
- Bupivacaine Hydrochloride Injection – 62
- Dexmedetomidine Hydrochloride Injection – 60

Several frequently recorded drugs also have high numbers of Current records.

## 6. Shortage Reasons

Shortage reasons were not reported in 1,144 records (71.5%).

Among records with reported reasons:

- Other – 182
- Demand increase – 134
- Shortage of an active ingredient – 53
- Discontinuation of manufacturing – 50
- Shipping delays – 20

The high percentage of missing reason information limits conclusions about the underlying causes of shortages.

## 7. Manufacturer Concentration

Manufacturer-level analysis identified several drugs with concentrated Current record distributions.

Examples include:

- Promethazine Injection: 80% of records belong to one manufacturer.
- Bupivacaine/Epinephrine Injection: 69.23%.
- Lorazepam Injection: 72.73%.
- Rifampin Capsule: 66.67%.

A record-based concentration index was also calculated to compare manufacturer distributions.

These measures do not represent actual market shares or manufacturing capacity.

## 8. Yearly Trends

The highest number of records by initial posting year, excluding the incomplete 2026 period, occurred in 2023 with 345 records.

The 2026 dataset contains 420 records, including 404 classified as To Be Discontinued.

Because 2026 is incomplete and status can change after initial posting, this result should not be interpreted as a confirmed annual increase in drug shortages.

## 9. Key Findings

1. Current records account for approximately 69.7% of the dataset.
2. Injection products represent approximately 62% of all records.
3. The top 15 manufacturers account for approximately 58.5% of records.
4. Shortage reasons are missing in 71.5% of records.
5. Lisdexamfetamine Capsule has the highest number of records among the analyzed drugs.
6. Several drugs show high manufacturer-level record concentration.
7. The 2023 posting year contains the highest completed-year record count.
8. Status distributions differ substantially across manufacturers and dosage forms.

## 10. Limitations

- FDA shortage records do not measure actual pharmacy or hospital inventory.
- Record counts do not represent market share or production volume.
- Missing shortage reasons limit causal analysis.
- Manufacturer names may represent different corporate naming conventions.
- Initial posting year does not establish shortage duration.
- The 2026 dataset is incomplete.
- A Resolved status does not guarantee that every presentation is available in the market.
- Manufacturer concentration measures are based on record counts, not supply capacity.

---

## Conclusion

This analysis provides a structured overview of FDA drug shortage records, highlighting status distributions, dosage form patterns, manufacturer representation, reported shortage reasons, and record-based manufacturer concentration.

The findings can support further investigation into drug shortage patterns. However, additional supply-chain, production, and market-level data would be required to assess actual shortage severity and supply vulnerability.


