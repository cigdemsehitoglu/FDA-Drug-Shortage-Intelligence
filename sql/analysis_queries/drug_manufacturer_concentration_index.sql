-- DRUG MANUFACTURER CONCENTRATION INDEX

WITH manufacturer_counts AS (
    SELECT
        generic_name,
        company_name,
        COUNT(*) AS current_records
    FROM drug_shortages
    WHERE status = 'Current'
    GROUP BY generic_name, company_name
),

drug_totals AS (
    SELECT
        generic_name,
        SUM(current_records) AS total_records,
        COUNT(*) AS manufacturer_count
    FROM manufacturer_counts
    GROUP BY generic_name
),

concentration AS (
    SELECT
        mc.generic_name,
        dt.total_records,
        dt.manufacturer_count,
        MAX(mc.current_records) AS top_manufacturer_records,
        SUM(
            (100.0 * mc.current_records / dt.total_records)
            * (100.0 * mc.current_records / dt.total_records)
        ) AS record_concentration_index
    FROM manufacturer_counts mc
    JOIN drug_totals dt
        ON mc.generic_name = dt.generic_name
    GROUP BY
        mc.generic_name,
        dt.total_records,
        dt.manufacturer_count
)

SELECT
    generic_name,
    total_records,
    manufacturer_count,
    top_manufacturer_records,
    ROUND(
        100.0 * top_manufacturer_records / total_records,
        2
    ) AS top_manufacturer_percentage,
    ROUND(record_concentration_index, 2) AS record_concentration_index
FROM concentration
WHERE total_records >= 5
ORDER BY record_concentration_index DESC
LIMIT 20;
