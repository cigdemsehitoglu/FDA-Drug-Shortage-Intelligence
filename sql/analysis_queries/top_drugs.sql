-- TOP DRUGS

SELECT
    generic_name,
    COUNT(*) AS shortage_records
FROM drug_shortages
GROUP BY generic_name
ORDER BY shortage_records DESC
LIMIT 15;
