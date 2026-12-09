
-- DEMAND INCREASE BY YEAR

SELECT
    strftime('%Y', initial_posting_date) AS posting_year,
    COUNT(*) AS shortage_records
FROM drug_shortages
WHERE shortage_reason = 'Demand increase for the drug'
GROUP BY posting_year
ORDER BY posting_year;
