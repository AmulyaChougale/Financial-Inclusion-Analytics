# Financial Inclusion Analytics – Financial Data Warehouse

## Project Overview

An end-to-end Financial Inclusion Analytics project designed to analyze loan portfolio performance, repayment behavior, collection efficiency, and financial inclusion using Python, MySQL, SQL, and Power BI.

The project demonstrates how raw financial data can be transformed into a structured data warehouse and converted into actionable business insights through SQL analytics and interactive dashboards.

## Business Objectives

- Analyze loan portfolio performance across branches, states, products, and borrower segments.
- Monitor repayment behavior and collection efficiency.
- Identify portfolio quality risks using Portfolio at Risk (PAR) metrics.
- Evaluate digital collection performance.
- Analyze loan vintage and portfolio trends.
- Build an analytical foundation for data-driven lending decisions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation, cleaning, loading, and validation |
| MySQL | Data storage and warehouse management |
| SQL | Data transformation and KPI calculations |
| Power BI | Interactive dashboards and visualization |
| Git & GitHub | Version control and project management |

## Data Warehouse Architecture

The project follows a structured data pipeline:

1. **Data Generation:** Generate financial datasets and introduce selected data-quality issues for testing.
2. **Data Profiling:** Examine missing values, duplicates, and data inconsistencies.
3. **Data Cleaning:** Clean loan records and prepare structured datasets.
4. **Data Loading:** Load datasets into staging and cleaned warehouse tables.
5. **Data Quality Testing:** Validate data integrity and uniqueness.
6. **KPI Development:** Calculate portfolio health, collection efficiency, digital collections, and vintage metrics.
7. **Visualization:** Connect warehouse outputs to Power BI for interactive reporting.

## Data Quality Results

The cleaning and validation process produced the following results:

| Data Quality Metric | Result |
|---|---:|
| Clean loan snapshots | 1,264,354 |
| Missing loan amounts | 0 |
| Duplicate loan-month keys | 0 |

## Key Business KPIs

The project includes SQL calculations and Power BI reporting for:

- Total Outstanding Portfolio
- Portfolio at Risk 30 Days (PAR30)
- Portfolio at Risk 90 Days (PAR90)
- Collection Efficiency
- Digital Collection Performance
- Loan Vintage Analysis
- Portfolio Health

### Selected Dashboard Metrics

| KPI | Result |
|---|---:|
| Total Outstanding | ₹23.45 Billion |
| PAR30 | 24.96% |
| PAR90 | 7.19% |



## Repository Structure

```text
Financial-Inclusion-Analytics/
│
├── data/
│   └── powerbi/
│       └── Dashboard.pbix
│
├── documentation/
│   ├── data_quality_test_results.md
│   ├── kpi_documentation.md
│   ├── raw_data_profiling.md
│   ├── schema_diagram.md
│   ├── seeded_issues.md
│   └── mermaid-diagram.png
│
├── scripts/
│   ├── clean_loanrecords.py
│   ├── export_warehouse.py
│   ├── generate_data.py
│   ├── load_data.py
│   ├── load_staging.py
│   ├── seed_issues.py
│   └── verify_data.py
│
├── sql/
│   ├── data_profiling.sql
│   ├── table_creation.sql
│   ├── kpi_collection_efficiency.sql
│   ├── kpi_digital_collections.sql
│   ├── kpi_portfolio_health.sql
│   └── kpi_vintage.sql
│
├── tests/
│   └── test_data_quality.py
│
├── requirements.txt
└── .gitignore
```

## Data Quality and Validation

The project incorporates data-quality checks for:

- Missing loan amounts
- Duplicate loan-month records
- Duplicate transaction identifiers
- Data consistency and integrity
- Validation of cleaned warehouse records

Python-based tests are included in the `tests/` directory.

## Power BI Dashboard

The Power BI dashboard provides an analytical view of financial inclusion and loan portfolio performance.

It focuses on:
- Portfolio outstanding and asset quality
- PAR30 and PAR90 monitoring
- Collection efficiency
- Digital collections
- Portfolio segmentation and trends

The Power BI file is available under `data/powerbi/`.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AmulyaChougale/Financial-Inclusion-Analytics.git
cd Financial-Inclusion-Analytics
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Install and start MySQL, create the required database, and configure your database connection settings locally.

Do not commit database passwords or credentials.

### 5. Run the project

Use the Python scripts in the `scripts/` directory and SQL scripts in the `sql/` directory according to the documented data pipeline.

### 6. Open the dashboard

Open `data/powerbi/Dashboard.pbix` using Microsoft Power BI Desktop.

## Future Enhancements

- Automate the data pipeline.
- Introduce scheduled warehouse refreshes.
- Add advanced portfolio risk segmentation.
- Develop predictive loan default models.
- Implement automated data-quality monitoring.

