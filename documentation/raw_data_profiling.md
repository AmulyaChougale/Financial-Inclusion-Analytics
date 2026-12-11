# Raw Data Profiling Report

## 1. Overview
Raw datasets were loaded into MySQL database `financial_inclusion_dw` before performing data cleaning or transformation.

## 2. Record Counts

| Table | Records |
|---|---:|
| raw_loans | 1,264,355 |
| raw_repayments | 772,844 |
| raw_branch_monthly | 734 |

## 3. Data Quality Issues Identified

1. Duplicate loan snapshot: LN000001, reporting month 2025-08-31.
2. Missing loan amount: One record.
3. Duplicate repayment transaction: TXN000000041.
4. Negative repayment amount: TXN000000031, amount -100 INR.
5. Amount unit mismatch: TXN000000021, amount 138889 stored in paise instead of INR. Correct value: ₹1,388.89.
6. Missing branch-month record: Branch KA001, reporting month 2025-06-30.

## 4. Profiling Conclusion

All six deliberately seeded data-quality issues were successfully identified during raw data profiling. The raw tables have been preserved without modifications. These findings will guide the subsequent data cleaning, validation, and transformation processes.