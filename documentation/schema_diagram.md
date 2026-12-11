
erDiagram
    DIM_DATE ||--o{ FACT_LOAN_MONTHLY : reporting_date
    DIM_DATE ||--o{ FACT_LOAN_MONTHLY : disbursement_date
    DIM_DATE ||--o{ FACT_REPAYMENT_TRANSACTION : payment_date

    DIM_STATE ||--o{ DIM_BRANCH : contains
    DIM_BRANCH ||--o{ FACT_LOAN_MONTHLY : serves
    DIM_BRANCH ||--o{ FACT_REPAYMENT_TRANSACTION : serves

    DIM_PRODUCT ||--o{ FACT_LOAN_MONTHLY : categorizes
    DIM_PRODUCT ||--o{ FACT_REPAYMENT_TRANSACTION : categorizes

    DIM_BORROWER_SEGMENT ||--o{ FACT_LOAN_MONTHLY : classifies
    DIM_BORROWER_SEGMENT ||--o{ FACT_REPAYMENT_TRANSACTION : classifies

    DIM_DATE {
        int date_key PK
        date full_date
        int month_number
        int quarter_number
        int year_number
    }

    DIM_STATE {
        int state_key PK
        varchar state_name
    }

    DIM_BRANCH {
        int branch_key PK
        varchar branch_id
        int state_key FK
    }

    DIM_PRODUCT {
        int product_key PK
        varchar product_type
    }

    DIM_BORROWER_SEGMENT {
        int segment_key PK
        varchar borrower_segment
    }

    FACT_LOAN_MONTHLY {
        bigint loan_monthly_key PK
        varchar loan_id
        int reporting_date_key FK
        int disbursement_date_key FK
        int branch_key FK
        int product_key FK
        int segment_key FK
        decimal amount_due
        decimal amount_paid
        decimal outstanding_principal
        int dpd
    }

    FACT_REPAYMENT_TRANSACTION {
        bigint repayment_key PK
        varchar transaction_id
        varchar loan_id
        int payment_date_key FK
        int branch_key FK
        int product_key FK
        int segment_key FK
        decimal payment_amount
        varchar payment_channel
    }
