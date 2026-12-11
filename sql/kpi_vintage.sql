WITH loan_master AS (
    SELECT
        loan_id,
        DATE_FORMAT(disbursement_date, '%Y-%m') AS vintage_month,
        MAX(loan_amount) AS original_loan_amount
    FROM clean_loans
    GROUP BY
        loan_id,
        DATE_FORMAT(disbursement_date, '%Y-%m')
),

cohort_base AS (
    SELECT
        vintage_month,
        COUNT(*) AS original_loan_count,
        SUM(original_loan_amount) AS original_cohort_principal
    FROM loan_master
    GROUP BY vintage_month
),

vintage_performance AS (
    SELECT
        DATE_FORMAT(disbursement_date, '%Y-%m') AS vintage_month,
        PERIOD_DIFF(
            DATE_FORMAT(reporting_month, '%Y%m'),
            DATE_FORMAT(disbursement_date, '%Y%m')
        ) AS mob,
        COUNT(DISTINCT loan_id) AS observed_loan_count,
        SUM(loan_amount - outstanding_principal)
            AS cumulative_principal_repaid
    FROM clean_loans
    GROUP BY
        DATE_FORMAT(disbursement_date, '%Y-%m'),
        PERIOD_DIFF(
            DATE_FORMAT(reporting_month, '%Y%m'),
            DATE_FORMAT(disbursement_date, '%Y%m')
        )
)

SELECT
    v.vintage_month,
    v.mob,
    c.original_loan_count,
    v.observed_loan_count,
    ROUND(c.original_cohort_principal, 2)
        AS original_cohort_principal,
    ROUND(v.cumulative_principal_repaid, 2)
        AS cumulative_principal_repaid,
    ROUND(
        v.cumulative_principal_repaid /
        NULLIF(c.original_cohort_principal, 0) * 100,
        2
    ) AS cumulative_repayment_percentage
FROM vintage_performance v
JOIN cohort_base c
    ON v.vintage_month = c.vintage_month
ORDER BY
    v.vintage_month,
    v.mob;