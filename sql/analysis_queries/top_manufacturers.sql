
-- TOP MANUFACTURERS

SELECT
    company_name,
    COUNT(*) AS shortage_records
FROM drug_shortages
GROUP BY company_name
ORDER BY shortage_records DESC
LIMIT 15;
