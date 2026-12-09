
-- YEARLY STATUS TREND

SELECT
    strftime('%Y', initial_posting_date) AS posting_year,

    COUNT(*) AS total_records,

    SUM(CASE
        WHEN status = 'Current' THEN 1
        ELSE 0
    END) AS current_records,

    SUM(CASE
        WHEN status = 'Resolved' THEN 1
        ELSE 0
    END) AS resolved_records,

    SUM(CASE
        WHEN status = 'To Be Discontinued' THEN 1
        ELSE 0
    END) AS discontinued_records

FROM drug_shortages

GROUP BY posting_year
ORDER BY posting_year;
