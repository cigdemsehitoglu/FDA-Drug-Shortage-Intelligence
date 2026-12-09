
-- RESOLVED RECORDS BY YEAR

SELECT
    strftime('%Y', initial_posting_date) AS posting_year,
    COUNT(*) AS resolved_records
FROM drug_shortages
WHERE status = 'Resolved'
GROUP BY posting_year
ORDER BY posting_year;
