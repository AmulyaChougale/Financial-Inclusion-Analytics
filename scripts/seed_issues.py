
import os
import pandas as pd

# Read the original, clean datasets
loans = pd.read_csv("data/raw/loans.csv")
repayments = pd.read_csv("data/raw/repayments.csv")

# Work on copies so original files remain unchanged
loans_seeded = loans.copy()
repayments_seeded = repayments.copy()

issues = []

# ISSUE 1: Duplicate monthly loan snapshot
duplicate_loan = loans_seeded.iloc[[0]].copy()
loans_seeded = pd.concat(
    [loans_seeded, duplicate_loan], ignore_index=True
)
issues.append(
    f"1. Duplicate loan snapshot: loan_id={duplicate_loan.iloc[0]['loan_id']}, "
    f"reporting_month={duplicate_loan.iloc[0]['reporting_month']}."
)

# ISSUE 2: Missing loan amount
missing_index = 10
missing_loan_id = loans_seeded.loc[missing_index, "loan_id"]
loans_seeded.loc[missing_index, "loan_amount"] = None
issues.append(
    f"2. Missing loan amount: loan_id={missing_loan_id}, "
    f"row index={missing_index}."
)

# ISSUE 3: Duplicate repayment transaction
duplicate_payment = repayments_seeded.iloc[[40]].copy()
duplicate_transaction_id = duplicate_payment.iloc[0]["transaction_id"]
repayments_seeded = pd.concat(
    [repayments_seeded, duplicate_payment], ignore_index=True
)
issues.append(
    f"3. Duplicate repayment transaction: "
    f"transaction_id={duplicate_transaction_id}."
)

# ISSUE 4: Amount stored in paise instead of INR
unit_index = 20
original_amount = repayments_seeded.loc[unit_index, "payment_amount"]
unit_transaction_id = repayments_seeded.loc[unit_index, "transaction_id"]

repayments_seeded.loc[unit_index, "payment_amount"] = original_amount * 100
repayments_seeded.loc[unit_index, "source_unit"] = "PAISE"

issues.append(
    f"4. Amount unit mismatch: transaction_id={unit_transaction_id}; "
    f"original INR amount={original_amount}; stored amount="
    f"{original_amount * 100} paise."
)

# ISSUE 5: Negative repayment amount
negative_index = 30
negative_transaction_id = repayments_seeded.loc[
    negative_index, "transaction_id"
]
repayments_seeded.loc[negative_index, "payment_amount"] = -100

issues.append(
    f"5. Negative repayment amount: "
    f"transaction_id={negative_transaction_id}; amount=-100."
)

# Create branch-month summary data
branch_monthly = (
    loans.groupby(["branch_id", "reporting_month"], as_index=False)
    .agg(
        loan_count=("loan_id", "nunique"),
        total_amount_due=("amount_due", "sum"),
        total_amount_paid=("amount_paid", "sum")
    )
)

# ISSUE 6: Remove one branch-month record
missing_branch = "KA001"
missing_month = "2025-06-30"

branch_monthly["reporting_month"] = pd.to_datetime(
    branch_monthly["reporting_month"]
)

target_month = pd.Timestamp(missing_month)

match = (
    (branch_monthly["branch_id"] == missing_branch)
    & (branch_monthly["reporting_month"] == target_month)
)

if not match.any():
    raise ValueError(
        f"Cannot seed missing branch-month: "
        f"{missing_branch}, {missing_month}. "
        "Check whether this branch-month exists."
    )

branch_monthly = branch_monthly.loc[~match].copy()

issues.append(
    f"6. Missing branch-month record: "
    f"branch_id={missing_branch}, reporting_month={missing_month}."
)

# Save separate seeded datasets
os.makedirs("data/raw", exist_ok=True)
os.makedirs("documentation", exist_ok=True)

loans_seeded.to_csv(
    "data/raw/loans_seeded.csv", index=False
)

repayments_seeded.to_csv(
    "data/raw/repayments_seeded.csv", index=False
)

branch_monthly.to_csv(
    "data/raw/branch_monthly.csv", index=False
)

# Save the issue register
with open(
    "documentation/seeded_issues.md",
    "w",
    encoding="utf-8"
) as file:
    file.write("# Seeded Data Quality Issues\n\n")
    file.write("These issues were deliberately introduced for testing.\n\n")
    for issue in issues:
        file.write(f"- {issue}\n")

print("Seeded datasets created successfully!")
print("Loan rows:", len(loans_seeded))
print("Repayment rows:", len(repayments_seeded))
print("Branch-month rows:", len(branch_monthly))
print("\nSeeded issues:")
for issue in issues:
    print("-", issue)
