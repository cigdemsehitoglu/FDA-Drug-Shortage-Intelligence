
-- DOSAGE FORM ANALYSIS
SELECT
    COALESCE(dosage_form, 'Not reported') AS dosage_form,
    COUNT(*) AS total_records
FROM drug_shortages
GROUP BY dosage_form
ORDER BY total_records DESC;
