
-- STATUS BY MANUFACTURER

SELECT
    company_name,
    SUM(CASE WHEN status = 'Current' THEN 1 ELSE 0 END) AS current_records,
    SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved_records,
    SUM(CASE WHEN status = 'To Be Discontinued' THEN 1 ELSE 0 END) AS discontinued_records,
    COUNT(*) AS total_records
FROM drug_shortages
GROUP BY company_name
ORDER BY total_records DESC
LIMIT 15;
