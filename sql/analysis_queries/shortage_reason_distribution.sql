
-- SHORTAGE REASON DISTRIBUTION

SELECT
    COALESCE(NULLIF(TRIM(shortage_reason), ''), 'Not reported') AS shortage_reason,
    COUNT(*) AS total_records
FROM drug_shortages
GROUP BY COALESCE(NULLIF(TRIM(shortage_reason), ''), 'Not reported')
ORDER BY total_records DESC;
