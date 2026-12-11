
import os
import numpy as np
import pandas as pd

# Reproducibility
np.random.seed(42)

# Project settings
OUTPUT_DIR = "data/raw"
os.makedirs(OUTPUT_DIR, exist_ok=True)

NUM_LOANS = 50000
AS_OF_DATE = pd.Timestamp("2026-12-31")

states = {
    "Karnataka": ["KA001", "KA002", "KA003"],
    "Maharashtra": ["MH001", "MH002", "MH003"],
    "Tamil Nadu": ["TN001", "TN002", "TN003"],
    "Uttar Pradesh": ["UP001", "UP002", "UP003"],
    "Rajasthan": ["RJ001", "RJ002", "RJ003"],
}

products = ["Microfinance", "Agriculture", "Small Business", "Personal"]
segments = ["Rural", "Urban", "Semi-Urban"]
channels = ["UPI", "Cash", "Bank Transfer", "Debit Card"]

loan_rows = []
repayment_rows = []

for i in range(NUM_LOANS):
    loan_id = f"LN{i+1:06d}"
    borrower_id = f"BR{i+1:06d}"

    state = np.random.choice(list(states.keys()))
    branch_id = np.random.choice(states[state])
    product = np.random.choice(products)
    segment = np.random.choice(segments)

    disbursement_date = pd.Timestamp(
        fake.date_between(
            start_date="-4y",
            end_date="-6m"
        )
    )

    loan_amount = float(
        np.random.choice([10000, 20000, 30000, 50000, 75000, 100000])
    )

    tenure = int(np.random.choice([12, 18, 24, 36]))
    installment = round(loan_amount / tenure, 2)

    # Monthly reporting snapshots, up to the fixed as-of date
    month_dates = pd.date_range(
        disbursement_date + pd.offsets.MonthEnd(0),
        AS_OF_DATE,
        freq="ME"
    )

    behavior = np.random.choice(
        ["Good", "Late", "Default"],
        p=[0.70, 0.20, 0.10]
    )

    for month_date in month_dates:
        months_elapsed = (
            (month_date.year - disbursement_date.year) * 12
            + month_date.month - disbursement_date.month
        )

        installments_due = min(months_elapsed + 1, tenure)

        if behavior == "Good":
            installments_paid = installments_due
            dpd = 0
        elif behavior == "Late":
            installments_paid = max(0, installments_due - 1)
            dpd = int(np.random.choice([5, 15, 35, 50]))
        else:
            installments_paid = max(
                0, installments_due - int(np.random.randint(2, 7))
            )
            dpd = int(np.random.choice([45, 75, 100, 150]))

        amount_due = round(installment * installments_due, 2)
        amount_paid = round(installment * installments_paid, 2)

        remaining_installments = max(0, tenure - installments_paid)
        outstanding = round(
            loan_amount * remaining_installments / tenure, 2
        )

        loan_rows.append({
            "loan_id": loan_id,
            "borrower_id": borrower_id,
            "state": state,
            "branch_id": branch_id,
            "product_type": product,
            "borrower_segment": segment,
            "disbursement_date": disbursement_date.date(),
            "loan_amount": loan_amount,
            "tenure_months": tenure,
            "monthly_installment": installment,
            "reporting_month": month_date.date(),
            "installments_due": installments_due,
            "installments_paid": installments_paid,
            "amount_due": amount_due,
            "amount_paid": amount_paid,
            "outstanding_principal": outstanding,
            "dpd": dpd
        })

    # Generate individual repayment transactions over at least two years
    payment_start = max(
        disbursement_date,
        AS_OF_DATE - pd.DateOffset(years=2)
    )

    payment_dates = pd.date_range(
        payment_start,
        AS_OF_DATE,
        freq="MS"
    )

    for payment_date in payment_dates:
        if behavior == "Good":
            payment_probability = 0.95
        elif behavior == "Late":
            payment_probability = 0.75
        else:
            payment_probability = 0.35

        if np.random.random() < payment_probability:
            payment_amount = round(
                installment * np.random.choice([0.5, 1, 1, 1.5]),
                2
            )

            # Digital payment share increases over time
            digital_probability = 0.25 + (
                0.65 * (payment_date.year - 2024) / 3
            )
            digital_probability = min(
                max(digital_probability, 0.10), 0.90
            )

            if np.random.random() < digital_probability:
                channel = np.random.choice(
                    ["UPI", "Bank Transfer", "Debit Card"]
                )
            else:
                channel = "Cash"

            repayment_rows.append({
                "transaction_id": f"TXN{len(repayment_rows)+1:09d}",
                "loan_id": loan_id,
                "payment_date": payment_date.date(),
                "payment_amount": payment_amount,
                "payment_channel": channel,
                "source_unit": "INR"
            })

# Convert to DataFrames
loans_df = pd.DataFrame(loan_rows)
repayments_df = pd.DataFrame(repayment_rows)

# Save CSV files
loans_df.to_csv(
    f"{OUTPUT_DIR}/loans.csv", index=False
)

repayments_df.to_csv(
    f"{OUTPUT_DIR}/repayments.csv", index=False
)

print("Synthetic data generated successfully!")
print("Loan records:", len(loans_df))
print("Repayment records:", len(repayments_df))
print("Loan columns:", list(loans_df.columns))
print("Repayment columns:", list(repayments_df.columns))
