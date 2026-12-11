import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Database configuration
PROJECT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_DIR / ".env")

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "financial_inclusion_dw")
if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is not configured in the .env file")

BATCH_SIZE = 1000
TOTAL_LOANS = 50000

connection_url = URL.create(
    "mysql+mysqlconnector",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True
)

insert_sql = text("""
    INSERT IGNORE INTO clean_loans (
        loan_id,
        borrower_id,
        state,
        branch_id,
        product_type,
        borrower_segment,
        disbursement_date,
        loan_amount,
        tenure_months,
        monthly_installment,
        reporting_month,
        installments_due,
        installments_paid,
        amount_due,
        amount_paid,
        outstanding_principal,
        dpd
    )
    SELECT
        loan_id,
        borrower_id,
        state,
        branch_id,
        product_type,
        borrower_segment,
        disbursement_date,
        COALESCE(loan_amount, verified_loan_amount),
        tenure_months,
        monthly_installment,
        reporting_month,
        installments_due,
        installments_paid,
        amount_due,
        amount_paid,
        outstanding_principal,
        dpd
    FROM (
        SELECT
            *,
            MAX(loan_amount) OVER (
                PARTITION BY loan_id
            ) AS verified_loan_amount,

            ROW_NUMBER() OVER (
                PARTITION BY loan_id, reporting_month
                ORDER BY reporting_month
            ) AS row_num

        FROM stg_loans
        WHERE loan_id BETWEEN :start_id AND :end_id
    ) AS ranked_loans
    WHERE row_num = 1
""")

try:
    with engine.connect() as connection:
        initial_count = connection.execute(
            text("SELECT COUNT(*) FROM clean_loans")
        ).scalar()

    print("Starting loan cleaning...")
    print("Existing cleaned records:", initial_count)

    for start in range(1, TOTAL_LOANS + 1, BATCH_SIZE):

        end = min(start + BATCH_SIZE - 1, TOTAL_LOANS)

        start_id = f"LN{start:06d}"
        end_id = f"LN{end:06d}"

        with engine.begin() as connection:
            connection.execute(
                insert_sql,
                {
                    "start_id": start_id,
                    "end_id": end_id
                }
            )

        print(f"Processed loans {start:,} to {end:,}")

    with engine.connect() as connection:
        final_count = connection.execute(
            text("SELECT COUNT(*) FROM clean_loans")
        ).scalar()

        missing_amounts = connection.execute(
            text("""
                SELECT COUNT(*)
                FROM clean_loans
                WHERE loan_amount IS NULL
            """)
        ).scalar()

        duplicate_keys = connection.execute(
            text("""
                SELECT COUNT(*)
                FROM (
                    SELECT loan_id, reporting_month
                    FROM clean_loans
                    GROUP BY loan_id, reporting_month
                    HAVING COUNT(*) > 1
                ) AS duplicates
            """)
        ).scalar()

    print("\nLOAN CLEANING RESULTS")
    print("Clean loan snapshots:", f"{final_count:,}")
    print("Missing loan amounts:", missing_amounts)
    print("Duplicate loan-month keys:", duplicate_keys)

    print("\nLoan cleaning completed.")

except Exception as error:
    print("\nERROR:", error)

finally:
    engine.dispose()
