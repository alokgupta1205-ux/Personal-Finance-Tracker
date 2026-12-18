# Personal Finance & Spending Analyzer

## Overview

Personal Finance & Spending Analyzer is a Python and MySQL project for tracking income and expenses, reviewing spending by category and month, comparing actual spending with budgets, and visualizing financial trends.

The project includes SQL schemas and sample data, Python database/query helpers, a Streamlit dashboard, and Plotly visualizations.


### Implemented

- MySQL database schema for categories, transactions, and monthly budgets
- Income and expense summaries
- Expense breakdown by category
- Monthly income, expense, and savings summaries
- Budget-versus-actual spending analysis
- Largest-expense and date-range queries
- Data preparation with pandas
- Interactive Streamlit dashboard
- Plotly charts for monthly activity, category expenses, savings, and budgets
- Transaction entry with validation
- Budget creation and update
- Transaction deletion helper
- VS Code task for launching the dashboard

### Verified

- Database connection configuration and required-setting validation
- Data preparation for the main financial and budget result sets
- Expense-category lookup against `PERSONAL_FINANCE_ANALYZER`
- Positive transaction and nonnegative budget validation
- Transaction and budget save/update logic
- Streamlit and Plotly dashboard source

### Still to Verify

- End-to-end dashboard availability after launch
- Manual transaction submission in the dashboard
- Manual budget submission and update in the dashboard
- Transaction deletion using an intentionally selected test record
- Comparison of Python query results with direct MySQL results
- Automated tests for validation, empty results, calculations, and database failures

## Dashboard Features

- Financial metric cards for total income, total expenses, and net savings
- Monthly income and expense comparison
- Category expense breakdown
- Monthly savings chart
- Month-filtered budget-versus-actual chart
- Dialog for adding transactions
- Dialog for setting or updating a monthly budget

## Technology Stack

- Python 3
- MySQL
- mysql-connector-python
- pandas
- Plotly
- Streamlit

## Project Structure

```text
personal_finance.sql             Original database, sample records, and analysis queries
personal_finance_analyzer.sql    Clean analyzer database schema and category seed data
python/
  config.py                      Loads local environment settings
  db_connection.py               Builds and validates MySQL connections
  queries.py                     Financial, transaction, category, and budget queries
  data_processing.py             Converts query results to pandas DataFrames
  data_entry.py                  Validates and writes transactions/budgets
  visualizations.py              Creates Plotly charts
  dashboard.py                   Streamlit dashboard application
docs/
  Requirements.md                Functional and technical requirements
  project_scope.md               Scope and project boundaries
  database_schema.md             Database documentation
.vscode/tasks.json               VS Code launch task
```

## Database Setup

Create and initialize the separate analyzer database using:

```sql
SOURCE personal_finance_analyzer.sql;
```

In MySQL Workbench, you can open `personal_finance_analyzer.sql` and execute it. The script creates:

- `PERSONAL_FINANCE_ANALYZER`
- `categories`
- `transactions`
- `budgets`
- Ten initial income and expense categories

The analyzer script does not create sample transactions or budgets and is not idempotent. Run it only against a fresh database setup.

The legacy `personal_finance.sql` contains a separate development database, fictional sample transactions and budgets, and analysis queries. Destructive `DROP TABLE` and `DELETE` statements have been removed. Like the analyzer setup script, it is intended for a fresh database; its table creation and sample-data inserts are not safe to rerun against an existing setup.

## Environment Configuration

Create `local.env` in the project root with database settings:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_DATABASE=PERSONAL_FINANCE_ANALYZER
```

`local.env` is excluded by `.gitignore`. Do not commit credentials.

## Installation

From the project root, install the Python dependencies:

```powers
py -m pip install -r requirements.txt
```

## Running the Dashboard

From the project root:

```powers
py -m streamlit run python/dashboard.py
```

In VS Code, run the **Run Personal Finance Dashboard** task.

Open the local Streamlit URL shown in the terminal.

## Validation Rules

- Transaction dates must be valid dates or `YYYY-MM-DD` values.
- Transaction amounts must be greater than zero.
- Transaction amounts can have at most two decimal places.
- Budget amounts must be nonnegative.
- Budget amounts can have at most two decimal places.
- Categories must exist in the database.
- Budgets can only be assigned to expense categories.
- Setting a budget for an existing category and month updates the existing amount.

## Project Boundaries

The initial version does not connect to banks, execute financial transactions, collect account registrations, or provide professional financial advice. Analysis accuracy depends on the completeness and quality of entered transaction data.
