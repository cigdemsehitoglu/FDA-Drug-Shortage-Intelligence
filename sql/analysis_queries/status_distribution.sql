
-- STATUS DISTRIBUTION

SELECT
    status,
    COUNT(*) AS total_records
FROM drug_shortages
GROUP BY status
ORDER BY total_records DESC;
