
-- CURRENT PERCENTAGE BY DRUG

SELECT
    generic_name,
    COUNT(*) AS total_records,
    SUM(CASE WHEN status = 'Current' THEN 1 ELSE 0 END) AS current_records,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Current' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS current_percentage
FROM drug_shortages
GROUP BY generic_name
HAVING COUNT(*) >= 5
ORDER BY current_percentage DESC, total_records DESC
LIMIT 20;
