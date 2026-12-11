import os
from pathlib import Path

import pandas as pd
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

EXPORT_DIR = PROJECT_DIR / "data" / "powerbi"
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

TABLES = [
    "dim_date",
    "dim_state",
    "dim_branch",
    "dim_product",
    "dim_borrower_segment",
    "fact_loan_monthly",
    "fact_repayment_transaction"
]

def main():
    url = URL.create(
        drivername="mysql+mysqlconnector",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME
    )

    engine = create_engine(url, pool_pre_ping=True)

    try:
        with engine.connect() as connection:
            print("Connected to:", connection.execute(
                text("SELECT DATABASE()")
            ).scalar())

        for table in TABLES:
            output_file = EXPORT_DIR / f"{table}.csv"
            query = f"SELECT * FROM `{table}`"

            print(f"\nExporting {table}...")

            first_chunk = True
            total_rows = 0

            for chunk in pd.read_sql(
                query, engine, chunksize=50000
            ):
                chunk.to_csv(
                    output_file,
                    index=False,
                    mode="w" if first_chunk else "a",
                    header=first_chunk
                )
                first_chunk = False
                total_rows += len(chunk)

            print(f"Exported {total_rows:,} rows.")
            print(f"File: {output_file}")

        print("\nALL WAREHOUSE TABLES EXPORTED!")

    finally:
        engine.dispose()

if __name__ == "__main__":
    main()
