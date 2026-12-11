import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# MySQL connection settings
PROJECT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_DIR / ".env")

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "financial_inclusion_dw")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is not configured in the .env file")
BATCH_SIZE = 10000

connection_url = URL.create(
    drivername="mysql+mysqlconnector",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True,
    connect_args={"connection_timeout": 30}
)


def load_in_batches(source_table, target_table):
    print(f"\nLoading {source_table} into {target_table}")

    with engine.connect() as connection:
        total_rows = connection.execute(
            text(f"SELECT COUNT(*) FROM {source_table}")
        ).scalar()

    print(f"Total source rows: {total_rows:,}")

    offset = 0

    while offset < total_rows:
        with engine.begin() as connection:
            result = connection.execute(
                text(f"""
                    INSERT INTO {target_table}
                    SELECT *
                    FROM {source_table}
                    LIMIT :batch_size OFFSET :row_offset
                """),
                {
                    "batch_size": BATCH_SIZE,
                    "row_offset": offset
                }
            )

        offset += BATCH_SIZE
        print(f"Processed up to {min(offset, total_rows):,} rows")

    print(f"Completed: {target_table}")


try:
    with engine.connect() as connection:
        print(
            "Connected to:",
            connection.execute(text("SELECT DATABASE()")).scalar()
        )

    load_in_batches("raw_loans", "stg_loans")
    load_in_batches("raw_repayments", "stg_repayments")
    load_in_batches("raw_branch_monthly", "stg_branch_monthly")

    print("\nAll staging tables loaded successfully!")

except Exception as error:
    print("\nLoading failed:")
    print(error)

finally:
    engine.dispose()
