from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from .db_connection import create_connection

def _validate_transaction(
    transaction_date,
    amount,
    category_name,
    description,
    payment_method,
):
    if isinstance(transaction_date, datetime):
        transaction_date = transaction_date.date()
    elif isinstance(transaction_date, str):
        try:
            transaction_date = date.fromisoformat(transaction_date.strip())
        except ValueError as exc:
            raise ValueError("Date must use YYYY-MM-DD format.") from exc
    elif not isinstance(transaction_date, date):
        raise ValueError("Date must be a date or YYYY-MM-DD string.")

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError("Amount must be a valid number.") from exc

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount > Decimal("99999999.99"):
        raise ValueError("Amount exceeds the database column limit.")

    if amount != amount.quantize(Decimal("0.01")):
        raise ValueError("Amount can have at most two decimal places.")

    category_name = str(category_name).strip()
    if not category_name or len(category_name) > 50:
        raise ValueError("Enter a category name of 1 to 50 characters.")

    description = description.strip() if description else None
    payment_method = payment_method.strip() if payment_method else None

    if description and len(description) > 250:
        raise ValueError("Description cannot exceed 250 characters.")

    if payment_method and len(payment_method) > 30:
        raise ValueError("Payment method cannot exceed 30 characters.")

    return (
        transaction_date,
        amount,
        category_name,
        description or None,
        payment_method or None,
    )


def add_transaction(
    transaction_date,
    amount,
    category_name,
    description=None,
    payment_method=None,
):
    (
        transaction_date,
        amount,
        category_name,
        description,
        payment_method,
    ) = _validate_transaction(
        transaction_date,
        amount,
        category_name,
        description,
        payment_method,
    )

    connection = create_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute(
            "SELECT category_id FROM categories WHERE category_name = %s",
            (category_name,),
        )
        category = cursor.fetchone()

        if category is None:
            raise ValueError(f"Unknown category: {category_name}")

        cursor.execute(
            """
            INSERT INTO transactions
                (transaction_date, amount, category_id, description, payment_method)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                transaction_date,
                amount,
                category[0],
                description,
                payment_method,
            ),
        )

        transaction_id = cursor.lastrowid
        connection.commit()
        return transaction_id
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

def save_budget(budget_month, budget_amount, category_name):
    if isinstance(budget_month, datetime):
        budget_month = budget_month.date()
    elif isinstance(budget_month, str):
        try:
            budget_month = date.fromisoformat(budget_month.strip())
        except ValueError as exc:
            raise ValueError("Budget month must use YYYY-MM-DD format.") from exc
    elif not isinstance(budget_month, date):
        raise ValueError("Budget month must be a date or YYYY-MM-DD string.")

    budget_month = date(budget_month.year, budget_month.month, 1)

    try:
        budget_amount = Decimal(str(budget_amount))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError("Budget amount must be a valid number.") from exc

    if not budget_amount.is_finite() or budget_amount < 0:
        raise ValueError("Budget amount cannot be negative.")

    if budget_amount > Decimal("99999999.99"):
        raise ValueError("Budget amount exceeds the database column limit.")

    if budget_amount != budget_amount.quantize(Decimal("0.01")):
        raise ValueError("Budget amount can have at most two decimal places.")

    category_name = str(category_name).strip()
    if not category_name or len(category_name) > 50:
        raise ValueError("Enter a valid category name.")

    connection = create_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute(
            """
            SELECT category_id, category_type
            FROM categories
            WHERE category_name = %s
            """,
            (category_name,),
        )
        category = cursor.fetchone()

        if category is None:
            raise ValueError(f"Unknown category: {category_name}")

        if category[1] != "Expense":
            raise ValueError("Budgets can only be set for expense categories.")

        cursor.execute(
            """
            INSERT INTO budgets
                (category_id, budget_month, budget_amount)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE budget_amount = %s
            """,
            (
                category[0],
                budget_month,
                budget_amount,
                budget_amount,
            ),
        )

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

def delete_transaction(transaction_id):
    if isinstance(transaction_id, bool):
        raise ValueError("Transaction ID must be a positive integer.")

    try:
        transaction_id = int(transaction_id)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "Transaction ID must be a positive integer."
        ) from exc

    if transaction_id <= 0:
        raise ValueError("Transaction ID must be a positive integer.")

    connection = create_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()
        cursor.execute(
            "DELETE FROM transactions WHERE transaction_id = %s",
            (transaction_id,),
        )
        deleted = cursor.rowcount == 1
        connection.commit()
        return deleted
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()