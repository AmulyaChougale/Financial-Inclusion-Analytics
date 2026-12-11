
import pandas as pd
import os

loans_path = "data/raw/loans.csv"
repayments_path = "data/raw/repayments.csv"

print("Checking generated files...")

print("\nLoans file exists:", os.path.exists(loans_path))
print("Repayments file exists:", os.path.exists(repayments_path))

loans = pd.read_csv(loans_path)
repayments = pd.read_csv(repayments_path)

print("\nLOAN DATA")
print("Rows:", len(loans))
print("Unique loans:", loans["loan_id"].nunique())
print("Missing values:", loans.isnull().sum().sum())
print("\nSample:")
print(loans.head(3))

print("\nREPAYMENT DATA")
print("Rows:", len(repayments))
print("Unique transactions:", repayments["transaction_id"].nunique())
print("Missing values:", repayments.isnull().sum().sum())
print("\nSample:")
print(repayments.head(3))

print("\nVerification completed!")
