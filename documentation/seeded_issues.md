# Seeded Data Quality Issues

These issues were deliberately introduced for testing.

- 1. Duplicate loan snapshot: loan_id=LN000001, reporting_month=2025-08-31.
- 2. Missing loan amount: loan_id=LN000001, row index=10.
- 3. Duplicate repayment transaction: transaction_id=TXN000000041.
- 4. Amount unit mismatch: transaction_id=TXN000000021; original INR amount=1388.89; stored amount=138889.0 paise.
- 5. Negative repayment amount: transaction_id=TXN000000031; amount=-100.
- 6. Missing branch-month record: branch_id=KA001, reporting_month=2025-06-30.
