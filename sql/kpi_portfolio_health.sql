SELECT
    reporting_month,
    ROUND(SUM(outstanding_principal), 2) AS total_outstanding,

    ROUND(
        SUM(
            CASE WHEN dpd > 30
            THEN outstanding_principal ELSE 0 END
        ), 2
    ) AS par30_amount,

    ROUND(
        SUM(
            CASE WHEN dpd > 30
            THEN outstanding_principal ELSE 0 END
        ) / NULLIF(SUM(outstanding_principal), 0) * 100,
        2
    ) AS par30_percentage,

    ROUND(
        SUM(
            CASE WHEN dpd > 90
            THEN outstanding_principal ELSE 0 END
        ), 2
    ) AS par90_amount,

    ROUND(
        SUM(
            CASE WHEN dpd > 90
            THEN outstanding_principal ELSE 0 END
        ) / NULLIF(SUM(outstanding_principal), 0) * 100,
        2
    ) AS par90_percentage

FROM clean_loans
GROUP BY reporting_month
ORDER BY reporting_month;