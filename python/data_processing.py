import pandas as pd

TRANSACTIONS_COLUMNS = [
    "transaction_date",
    "category_name",
    "amount",
    "description",
    "payment_method"
]

EXPENSE_BREAKDOWN_COLUMNS = [
    "category_name",
    "total_spent",
    "transaction_count",
    "average_transaction"
]

MONTHLY_SUMMARY_COLUMNS = [
    "month",
    "total_income",
    "total_expenses",
    "net_savings"
]

BUDGET_COMPARISON_COLUMNS = [
    "month",
    "category_name",
    "budget_amount",
    "actual_spending",
    "remaining_budget",
    "budget_status"
]

LARGEST_EXPENSES_COLUMNS = [
    "transaction_date",
    "transaction_id",
    "category_name",
    "amount",
    "description",
    "payment_method"
]

FINANCIAL_SUMMARY_COLUMNS = [
    "total_income",
    "total_expenses",
    "net_savings"
]

def prepare_transactions(records):
    transactions = pd.DataFrame.from_records(records,
                                             columns = TRANSACTIONS_COLUMNS)

    transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"],
                                                      errors = "coerce"
    )

    return transactions

def prepare_expense_breakdown(records):
    return pd.DataFrame.from_records(
        records,
        columns = EXPENSE_BREAKDOWN_COLUMNS
    )

def prepare_monthly_summary(records):
    return pd.DataFrame.from_records(
        records,
        columns = MONTHLY_SUMMARY_COLUMNS
    )

def prepare_budget_comparison(records):
    return pd.DataFrame.from_records(
        records,
        columns = BUDGET_COMPARISON_COLUMNS
    )


def prepare_largest_expenses(records):
    expenses = pd.DataFrame.from_records(
        records,
        columns = LARGEST_EXPENSES_COLUMNS
    )

    expenses["transaction_date"] = pd.to_datetime(
        expenses["transaction_date"],
        errors = "coerce"
    )
    return expenses

def prepare_financial_summary(record):
    records = [record] if record is not None else []
    return pd.DataFrame.from_records(
        records,
        columns = FINANCIAL_SUMMARY_COLUMNS
    )