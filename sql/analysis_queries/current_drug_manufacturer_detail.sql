
-- CURRENT DRUG AND MANUFACTURER DETAIL

SELECT
    generic_name,
    company_name,
    COUNT(*) AS current_records
FROM drug_shortages
WHERE status = 'Current'
GROUP BY generic_name, company_name
ORDER BY generic_name, current_records DESC;
