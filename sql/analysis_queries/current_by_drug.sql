-- CURRENT RECORDS BY DRUG

SELECT
    generic_name,
    COUNT(*) AS current_records
FROM drug_shortages
WHERE status = 'Current'
GROUP BY generic_name
ORDER BY current_records DESC
LIMIT 15;
