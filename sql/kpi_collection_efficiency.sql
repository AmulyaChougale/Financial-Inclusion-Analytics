SELECT
    reporting_month,

    ROUND(SUM(amount_due), 2) AS total_amount_due,

    ROUND(SUM(amount_paid), 2) AS total_amount_collected,

    ROUND(
        SUM(amount_paid) /
        NULLIF(SUM(amount_due), 0) * 100,
        2
    ) AS collection_efficiency_percentage

FROM clean_loans
GROUP BY reporting_month
ORDER BY reporting_month;