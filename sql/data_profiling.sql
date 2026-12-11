USE financial_inclusion_dw;

-- 1. Check duplicate loan snapshots
SELECT
    loan_id,
    reporting_month,
    COUNT(*) AS duplicate_count
FROM raw_loans
GROUP BY loan_id, reporting_month
HAVING COUNT(*) > 1
LIMIT 20;

-- 2. Check missing loan amounts
SELECT COUNT(*) AS missing_loan_amounts
FROM raw_loans
WHERE loan_amount IS NULL;

-- 3. Check duplicate repayment transactions
SELECT
    transaction_id,
    COUNT(*) AS duplicate_count
FROM raw_repayments
GROUP BY transaction_id
HAVING COUNT(*) > 1
LIMIT 20;

-- 4. Check negative repayment amounts
SELECT *
FROM raw_repayments
WHERE payment_amount < 0;

-- 5. Check amount unit mismatch
SELECT *
FROM raw_repayments
WHERE source_unit = 'PAISE';

-- 6. Check missing branch-month record
SELECT *
FROM raw_branch_monthly
WHERE branch_id = 'KA001'
  AND reporting_month = '2025-06-30';