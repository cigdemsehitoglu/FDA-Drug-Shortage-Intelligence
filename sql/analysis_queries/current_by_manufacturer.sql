-- CURRENT RECORDS BY MANUFACTURER

SELECT
    company_name,
    COUNT(*) AS current_records
FROM drug_shortages
WHERE status = 'Current'
GROUP BY company_name
ORDER BY current_records DESC
LIMIT 15;
