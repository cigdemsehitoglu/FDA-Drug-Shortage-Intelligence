
-- CURRENT DRUGS BY MANUFACTURER COUNT

SELECT
    generic_name,
    COUNT(*) AS current_records,
    COUNT(DISTINCT company_name) AS manufacturer_count
FROM drug_shortages
WHERE status = 'Current'
GROUP BY generic_name
ORDER BY manufacturer_count DESC, current_records DESC
LIMIT 20;
