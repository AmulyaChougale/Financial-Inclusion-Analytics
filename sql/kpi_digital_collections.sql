-- 1. Overall digital collection share
SELECT
    COUNT(*) AS total_transactions,

    ROUND(SUM(payment_amount), 2) AS total_collection_value,

    ROUND(
        SUM(
            CASE
                WHEN payment_channel IN
                    ('UPI', 'Bank Transfer', 'Debit Card')
                THEN payment_amount
                ELSE 0
            END
        ), 2
    ) AS digital_collection_value,

    SUM(
        CASE
            WHEN payment_channel IN
                ('UPI', 'Bank Transfer', 'Debit Card')
            THEN 1 ELSE 0
        END
    ) AS digital_transaction_count,

    ROUND(
        SUM(
            CASE
                WHEN payment_channel IN
                    ('UPI', 'Bank Transfer', 'Debit Card')
                THEN payment_amount
                ELSE 0
            END
        ) / NULLIF(SUM(payment_amount), 0) * 100,
        2
    ) AS digital_value_share_percentage,

    ROUND(
        SUM(
            CASE
                WHEN payment_channel IN
                    ('UPI', 'Bank Transfer', 'Debit Card')
                THEN 1 ELSE 0
            END
        ) / COUNT(*) * 100,
        2
    ) AS digital_transaction_share_percentage

FROM clean_repayments;


-- 2. Monthly digital collection share and MoM/YoY growth
WITH monthly AS (
    SELECT
        DATE_FORMAT(payment_date, '%Y-%m-01') AS month_start,
        SUM(payment_amount) AS total_value,
        SUM(
            CASE
                WHEN payment_channel IN
                    ('UPI', 'Bank Transfer', 'Debit Card')
                THEN payment_amount ELSE 0
            END
        ) AS digital_value
    FROM clean_repayments
    GROUP BY DATE_FORMAT(payment_date, '%Y-%m-01')
),
shares AS (
    SELECT
        month_start,
        ROUND(digital_value / NULLIF(total_value, 0) * 100, 2)
            AS digital_share
    FROM monthly
),
trends AS (
    SELECT
        month_start,
        digital_share,
        LAG(digital_share, 1) OVER (ORDER BY month_start)
            AS previous_month_share,
        LAG(digital_share, 12) OVER (ORDER BY month_start)
            AS previous_year_share
    FROM shares
)
SELECT
    month_start,
    digital_share,
    ROUND(digital_share - previous_month_share, 2)
        AS mom_change_pp,
    ROUND(
        (digital_share - previous_month_share) /
        NULLIF(previous_month_share, 0) * 100,
        2
    ) AS mom_growth_percentage,
    ROUND(digital_share - previous_year_share, 2)
        AS yoy_change_pp,
    ROUND(
        (digital_share - previous_year_share) /
        NULLIF(previous_year_share, 0) * 100,
        2
    ) AS yoy_growth_percentage
FROM trends
ORDER BY month_start;


-- 3. Average payment by channel
SELECT
    payment_channel,
    COUNT(*) AS transactions,
    ROUND(SUM(payment_amount), 2) AS total_collection_inr,
    ROUND(AVG(payment_amount), 2) AS average_payment_inr
FROM clean_repayments
GROUP BY payment_channel
ORDER BY total_collection_inr DESC;