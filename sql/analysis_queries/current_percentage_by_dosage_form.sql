
-- CURRENT PERCENTAGE BY DOSAGE FORM

SELECT
    COALESCE(dosage_form, 'Not reported') AS dosage_form,
    COUNT(*) AS total_records,
    SUM(CASE WHEN status = 'Current' THEN 1 ELSE 0 END) AS current_records,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Current' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS current_percentage
FROM drug_shortages
GROUP BY dosage_form
HAVING COUNT(*) >= 5
ORDER BY current_percentage DESC;
