
-- MANUFACTURER CONCENTRATION BY DRUG

WITH manufacturer_counts AS (
    SELECT
        generic_name,
        company_name,
        COUNT(*) AS current_records
    FROM drug_shortages
    WHERE status = 'Current'
    GROUP BY generic_name, company_name
),

ranked_manufacturers AS (
    SELECT
        generic_name,
        company_name,
        current_records,
        SUM(current_records) OVER (
            PARTITION BY generic_name
        ) AS drug_total_records,
        ROW_NUMBER() OVER (
            PARTITION BY generic_name
            ORDER BY current_records DESC, company_name
        ) AS manufacturer_rank
    FROM manufacturer_counts
)

SELECT
    generic_name,
    company_name AS top_manufacturer,
    current_records AS manufacturer_records,
    drug_total_records,
    ROUND(
        100.0 * current_records / drug_total_records,
        2
    ) AS manufacturer_percentage
FROM ranked_manufacturers
WHERE manufacturer_rank = 1
ORDER BY manufacturer_percentage DESC, drug_total_records DESC
LIMIT 20;
