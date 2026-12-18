# Development Progress

**Project:** Personal Finance & Spending Analyzer  
**Progress recorded:** 2026-10-27

## Project Goal

Build a learning and portfolio application that helps users understand income, expenses, savings, category spending, monthly trends, and budgets. The project uses MySQL and Python, with pandas for data handling, Plotly for interactive charts, and Streamlit for the approved dashboard.

The application will not connect to banks, execute financial transactions, or provide AI/ML predictions. Preserve the existing sample database and SQL analysis work. Do not hardcode permanent user transactions or budgets.

## Databases and SQL

The original `personal_finance` database contains fictional development records. Its source file, `personal_finance.sql`, preserves the analysis queries and demo data. Its destructive `DROP TABLE` and `DELETE` statements have been removed. Run the script only against a fresh database because its table creation and inserts are not safe to rerun against an existing setup.

The separate `personal_finance_analyzer.sql` creates the `PERSONAL_FINANCE_ANALYZER` database, its `categories`, `transactions`, and `budgets` tables, and the ten standard categories. It contains no sample transaction or budget rows. Run it only once against a fresh database; it is not idempotent.

The Python connection currently resolves `DB_DATABASE` as `PERSONAL_FINANCE_ANALYZER`. The expense-category query succeeded against the configured database. The source schema uses positive transaction amounts, nonnegative budget amounts, and a unique key on budget category/month.

## Python Modules

- `python/config.py` loads local settings from `local.env`.
- `python/db_connection.py` builds the connection configuration, validates required values, and creates MySQL connections.
- `python/queries.py` provides financial summaries, category and date-range lookups, largest expenses, and budget-versus-actual results.
- `python/data_processing.py` prepares query results as pandas DataFrames with stable columns.
- `python/data_entry.py` validates and adds transactions, saves or updates budgets, and deletes transactions by ID.
- `python/visualizations.py` creates Plotly charts for monthly income and expenses, category expenses, savings, and budget comparisons.
- `python/dashboard.py` displays financial metrics and charts in tabs, with dialogs for adding transactions and setting budgets.
- `.vscode/tasks.json` defines a task for launching the Streamlit dashboard from the workspace root.

## Environment and Security

The active Python environment is Python 3.13.15. pandas 2.3.1, Matplotlib 3.10.7, Seaborn 0.13.2, Plotly, and Streamlit 1.48.1 were verified. Python 3.15 has not been installed or tested for this project.

Database credentials are read from `local.env`; their values are intentionally not recorded here. The root `.gitignore` excludes `local.env`, `__pycache__/`, and `*.py[cod]`. Do not commit credentials.

## Verified Checkpoints

- The database connection test succeeded.
- The date-range query returned 21 rows for March through May 2025.
- Data preparation was exercised for transactions, expense breakdown, monthly summaries, budgets, largest expenses, and the financial summary.
- Monthly income/expense, category expense, and savings charts were displayed. Plotly rendering replaced the earlier Matplotlib rendering in the dashboard.
- Manual transaction entry succeeded once in the original development database. The presence of that test record has not been rechecked; preserve existing records unless deletion is intentional.
- The configured expense-category lookup succeeded.
- Negative transaction and budget values were rejected before a database write.
- The transaction-entry and budget dialogs are present in the dashboard source. A complete run and successful submission from each dialog have not been confirmed.
- Python diagnostics reported no errors for the dashboard during the last review.

## Current Known Issue

In the Budgets tab, `selected_month` is assigned only when at least one usable month exists. The chart call must remain inside that same branch. Otherwise, a nonempty budget result with no valid month can leave `selected_month` undefined.

The latest dashboard task previously printed a local URL and then stopped with exit code 1. The exact cause was not confirmed. Retest the task after the budget-tab guard is corrected.

## Remaining Work

1. Keep the budget chart call inside the branch that assigns `selected_month`.
2. Run the dashboard through the VS Code task and confirm it remains available in the browser.
3. Test the manual transaction dialog and budget dialog using only intended data in `PERSONAL_FINANCE_ANALYZER`.
4. Test updating a budget for an already existing category/month.
5. Decide whether to test deletion using a known record; deleting an existing transaction is destructive and has not been tested.
6. Compare Python query results with direct MySQL results where available and add focused automated tests for validation, empty results, calculations, and database failures.
7. Update the README and database schema documentation to match the current implementation, then prepare the project for portfolio sharing.

## Working Approach

Development proceeds one manageable component at a time. Explain each change, let the project owner type and understand the code, then test it before proceeding. Preserve the original SQL work and sample records. Avoid unnecessary user registration or collection of phone numbers for the first version.