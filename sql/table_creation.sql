CREATE DATABASE financial_inclusion_dw;

USE financial_inclusion_dw;

SELECT DATABASE();


USE financial_inclusion_dw;

CREATE TABLE raw_loans (
    loan_id VARCHAR(30),
    borrower_id VARCHAR(30),
    state VARCHAR(50),
    branch_id VARCHAR(30),
    product_type VARCHAR(50),
    borrower_segment VARCHAR(50),
    disbursement_date DATE,
    loan_amount DECIMAL(15,2),
    tenure_months INT,
    monthly_installment DECIMAL(15,2),
    reporting_month DATE,
    installments_due INT,
    installments_paid INT,
    amount_due DECIMAL(15,2),
    amount_paid DECIMAL(15,2),
    outstanding_principal DECIMAL(15,2),
    dpd INT
);

CREATE TABLE raw_repayments (
    transaction_id VARCHAR(40),
    loan_id VARCHAR(30),
    payment_date DATE,
    payment_amount DECIMAL(15,2),
    payment_channel VARCHAR(30),
    source_unit VARCHAR(10)
);


SHOW TABLES;


USE financial_inclusion_dw;

CREATE TABLE raw_branch_monthly (
    branch_id VARCHAR(30),
    reporting_month DATE,
    loan_count INT,
    total_amount_due DECIMAL(18,2),
    total_amount_paid DECIMAL(18,2)
);


USE financial_inclusion_dw;

SELECT 'raw_loans' AS table_name, COUNT(*) AS total_rows
FROM raw_loans

UNION ALL

SELECT 'raw_repayments', COUNT(*)
FROM raw_repayments

UNION ALL

SELECT 'raw_branch_monthly', COUNT(*)
FROM raw_branch_monthly;