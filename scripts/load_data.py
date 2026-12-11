
import os
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from sqlalchemy.exc import SQLAlchemyError


# --------------------------------------------------
# 1. DATABASE CONFIGURATION
# --------------------------------------------------
# --------------------------------------------------
# 1. DATABASE CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_DIR / ".env")

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "financial_inclusion_dw")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is not configured in the .env file")


# --------------------------------------------------
# 2. PROJECT PATHS
# --------------------------------------------------

DATA_DIR = PROJECT_DIR / "data" / "raw"

LOANS_FILE = DATA_DIR / "loans_seeded.csv"
REPAYMENTS_FILE = DATA_DIR / "repayments_seeded.csv"
BRANCH_FILE = DATA_DIR / "branch_monthly.csv"


# --------------------------------------------------
# 3. CREATE DATABASE CONNECTION
# --------------------------------------------------

def create_db_engine():

    connection_url = URL.create(
        drivername="mysql+mysqlconnector",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME
    )

    # Safe diagnostic output: does not display the password
    print("\nDatabase connection settings:")
    print("Host:", connection_url.host)
    print("Port:", connection_url.port)
    print("Username:", connection_url.username)
    print("Database:", connection_url.database)

    engine = create_engine(
        connection_url,
        pool_pre_ping=True
    )

    return engine


# --------------------------------------------------
# 4. TEST DATABASE CONNECTION
# --------------------------------------------------

def test_connection(engine):

    with engine.connect() as connection:
        database = connection.execute(
            text("SELECT DATABASE()")
        ).scalar()

    print("\nMySQL connection successful!")
    print("Connected database:", database)


# --------------------------------------------------
# 5. LOAD CSV INTO MYSQL
# --------------------------------------------------

def load_csv(engine, file_path, table_name):

    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    print(f"\nReading: {file_path.name}")

    df = pd.read_csv(file_path)

    print("Rows found:", len(df))
    print("Columns:", list(df.columns))

    print(f"Loading data into {table_name}...")

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False,
        chunksize=5000,
        method="multi"
    )

    print(f"Successfully loaded {len(df)} rows into {table_name}.")


# --------------------------------------------------
# 6. VERIFY LOADED RECORD COUNTS
# --------------------------------------------------

def verify_table_counts(engine):

    tables = [
        "raw_loans",
        "raw_repayments",
        "raw_branch_monthly"
    ]

    print("\nMYSQL TABLE RECORD COUNTS")
    print("-------------------------")

    with engine.connect() as connection:

        for table in tables:

            result = connection.execute(
                text(f"SELECT COUNT(*) FROM {table}")
            ).scalar()

            print(f"{table}: {result:,} rows")


# --------------------------------------------------
# 7. MAIN EXECUTION
# --------------------------------------------------

def main():

    engine = None

    try:

        print("FINANCIAL INCLUSION DATA LOADING")
        print("================================")

        # Create connection
        engine = create_db_engine()

        # Test connection before loading anything
        test_connection(engine)

        # Load seeded datasets into existing raw tables
        load_csv(
            engine,
            LOANS_FILE,
            "raw_loans"
        )

        load_csv(
            engine,
            REPAYMENTS_FILE,
            "raw_repayments"
        )

        load_csv(
            engine,
            BRANCH_FILE,
            "raw_branch_monthly"
        )

        # Verify record counts
        verify_table_counts(engine)

        print("\nDATA LOADING COMPLETED SUCCESSFULLY!")

    except FileNotFoundError as error:

        print("\nFILE ERROR:", error)
        sys.exit(1)

    except SQLAlchemyError as error:

        print("\nDATABASE ERROR:")
        print(error)
        sys.exit(1)

    except Exception as error:

        print("\nUNEXPECTED ERROR:")
        print(error)
        sys.exit(1)

    finally:

        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    main()
