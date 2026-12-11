import os
from pathlib import Path

import pytest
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

connection_url = URL.create(
    "mysql+mysqlconnector",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
@pytest.fixture(scope="module")
def engine():
    db_engine = create_engine(connection_url, pool_pre_ping=True)
    yield db_engine
    db_engine.dispose()


@pytest.fixture
def scalar(engine):
    def execute(query):
        with engine.connect() as connection:
            return connection.execute(text(query)).scalar()
    return execute


# ==========================================
# LOAN DATA QUALITY TESTS
# ==========================================

def test_loan_snapshot_count(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans") == 1264354


def test_unique_loan_count(scalar):
    assert scalar("SELECT COUNT(DISTINCT loan_id) FROM clean_loans") == 50000


def test_no_null_loan_ids(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE loan_id IS NULL") == 0


def test_no_null_loan_amounts(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE loan_amount IS NULL") == 0


def test_no_negative_loan_amounts(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE loan_amount < 0") == 0


def test_no_duplicate_loan_months(scalar):
    duplicates = scalar("""
        SELECT COUNT(*) FROM (
            SELECT loan_id, reporting_month
            FROM clean_loans
            GROUP BY loan_id, reporting_month
            HAVING COUNT(*) > 1
        ) d
    """)
    assert duplicates == 0


def test_nonnegative_dpd(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE dpd < 0") == 0


def test_nonnegative_amount_due(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE amount_due < 0") == 0


def test_nonnegative_amount_paid(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE amount_paid < 0") == 0


def test_nonnegative_installments_due(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE installments_due < 0") == 0


def test_nonnegative_installments_paid(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_loans WHERE installments_paid < 0") == 0


# ==========================================
# REPAYMENT DATA QUALITY TESTS
# ==========================================

def test_repayment_count(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_repayments") == 772842


def test_unique_transaction_ids(scalar):
    assert scalar("SELECT COUNT(DISTINCT transaction_id) FROM clean_repayments") == 772842


def test_no_null_transaction_ids(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_repayments WHERE transaction_id IS NULL") == 0


def test_no_negative_repayments(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_repayments WHERE payment_amount < 0") == 0


def test_all_repayments_in_inr(scalar):
    assert scalar("""
        SELECT COUNT(*) FROM clean_repayments
        WHERE source_unit <> 'INR'
    """) == 0


def test_positive_payment_amounts(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_repayments WHERE payment_amount <= 0") == 0


def test_no_null_payment_dates(scalar):
    assert scalar("SELECT COUNT(*) FROM clean_repayments WHERE payment_date IS NULL") == 0


def test_no_null_payment_channels(scalar):
    assert scalar("""
        SELECT COUNT(*) FROM clean_repayments
        WHERE payment_channel IS NULL OR payment_channel = ''
    """) == 0


# ==========================================
# DIMENSION AND FACT TABLE TESTS
# ==========================================

def test_date_dimension_count(scalar):
    assert scalar("SELECT COUNT(*) FROM dim_date") == 1492


def test_state_dimension_count(scalar):
    assert scalar("SELECT COUNT(*) FROM dim_state") == 5


def test_branch_dimension_count(scalar):
    assert scalar("SELECT COUNT(*) FROM dim_branch") == 15


def test_product_dimension_count(scalar):
    assert scalar("SELECT COUNT(*) FROM dim_product") == 4


def test_borrower_segment_count(scalar):
    assert scalar("SELECT COUNT(*) FROM dim_borrower_segment") == 3


def test_loan_fact_count(scalar):
    assert scalar("SELECT COUNT(*) FROM fact_loan_monthly") == 1264354


def test_repayment_fact_count(scalar):
    assert scalar("SELECT COUNT(*) FROM fact_repayment_transaction") == 772842


def test_loan_fact_reporting_dates(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_loan_monthly f
        LEFT JOIN dim_date d
            ON f.reporting_date_key = d.date_key
        WHERE d.date_key IS NULL
    """)
    assert missing == 0


def test_loan_fact_disbursement_dates(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_loan_monthly f
        LEFT JOIN dim_date d
            ON f.disbursement_date_key = d.date_key
        WHERE d.date_key IS NULL
    """)
    assert missing == 0


def test_repayment_fact_dates(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_repayment_transaction f
        LEFT JOIN dim_date d
            ON f.payment_date_key = d.date_key
        WHERE d.date_key IS NULL
    """)
    assert missing == 0


def test_loan_fact_branch_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_loan_monthly f
        LEFT JOIN dim_branch d ON f.branch_key = d.branch_key
        WHERE d.branch_key IS NULL
    """)
    assert missing == 0


def test_repayment_fact_branch_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_repayment_transaction f
        LEFT JOIN dim_branch d ON f.branch_key = d.branch_key
        WHERE d.branch_key IS NULL
    """)
    assert missing == 0


def test_loan_fact_product_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_loan_monthly f
        LEFT JOIN dim_product d ON f.product_key = d.product_key
        WHERE d.product_key IS NULL
    """)
    assert missing == 0


def test_repayment_fact_product_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_repayment_transaction f
        LEFT JOIN dim_product d ON f.product_key = d.product_key
        WHERE d.product_key IS NULL
    """)
    assert missing == 0


def test_loan_fact_segment_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_loan_monthly f
        LEFT JOIN dim_borrower_segment d ON f.segment_key = d.segment_key
        WHERE d.segment_key IS NULL
    """)
    assert missing == 0


def test_repayment_fact_segment_keys(scalar):
    missing = scalar("""
        SELECT COUNT(*)
        FROM fact_repayment_transaction f
        LEFT JOIN dim_borrower_segment d ON f.segment_key = d.segment_key
        WHERE d.segment_key IS NULL
    """)
    assert missing == 0


# ==========================================
# SEEDED ISSUE TRACKING
# ==========================================

def test_known_missing_branch_month(scalar):
    # This missing record was deliberately seeded.
    missing = scalar("""
        SELECT COUNT(*)
        FROM clean_branch_monthly
        WHERE branch_id = 'KA001'
          AND reporting_month = '2025-06-30'
    """)
    assert missing == 0
