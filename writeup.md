# Project Summary and Reflection

The Financial Inclusion Analytics project implements an end-to-end data warehouse solution using Python, MySQL and Power BI. It transforms loan and repayment data into structured datasets for analysing portfolio performance, repayment behaviour and digital collections.

The workflow includes data profiling, cleaning, validation, warehouse loading and dashboard development. Six data-quality scenarios were considered: duplicate loan snapshots, missing loan amounts, duplicate repayment transactions, inconsistent currency units, negative repayment amounts and missing branch-month records. Automated tests and SQL checks support data validation.

The warehouse distinguishes monthly loan-level snapshots from individual repayment transactions, supporting consistent portfolio and collection analysis. Key metrics include PAR30, PAR90, collection efficiency, repayment vintage and digital collection share.

PAR30 was selected for independent validation using the ratio of outstanding principal from loans overdue by more than 30 days to total outstanding principal. The hand-calculated result should be compared with the SQL and Power BI values for the same reporting date.

The project highlights the importance of data quality, appropriate data modelling and consistent KPI definitions in producing reliable financial analytics. It also demonstrates how data engineering and business intelligence tools can be combined to support portfolio monitoring and informed decision-making.