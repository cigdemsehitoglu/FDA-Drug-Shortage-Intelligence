
-- RESOLVED RECORDS BY MANUFACTURER

SELECT
    company_name,
    COUNT(*) AS resolved_records
FROM drug_shortages
WHERE status = 'Resolved'
GROUP BY company_name
ORDER BY resolved_records DESC
LIMIT 15;
