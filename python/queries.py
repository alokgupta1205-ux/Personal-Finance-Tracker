from .db_connection import create_connection

FINANCIAL_SUMMARY_QUERY = """
SELECT 
    SUM(CASE WHEN c.category_type = 'Income'
        THEN t.amount else 0 end) AS total_income,
    SUM(CASE WHEN c.category_type = 'Expense'
        THEN t.amount else 0 end) AS total_expenses,
    SUM(CASE WHEN c.category_type = 'Income' THEN t.amount 
        when c.category_type = 'Expense'
        THEN -t.amount 
        ELSE 0 END) AS net_savings
        FROM transactions t
        JOIN categories as c
        ON t.category_id = c.category_id;"""

EXPENSE_BREAKDOWN_QUERY = """
SELECT 
    c.category_name,
    SUM(t.amount) AS total_spent,
    COUNT(t.transaction_id) AS transaction_count,
    ROUND(AVG(t.amount), 2) AS average_transaction
FROM transactions as t
JOIN categories as c
    on t.category_id = c.category_id
where c.category_type = 'Expense'
GROUP BY c.category_id, c.category_name
ORDER BY total_spent DESC;"""


MONTHLY_FINANCIAL_SUMMARY_QUERY = """
SELECT
    DATE_FORMAT(t.transaction_date, '%Y-%m') AS month,
    SUM(
        CASE
            WHEN c.category_type = 'Income' THEN t.amount
            ELSE 0
        END
    ) AS total_income,
    SUM(
        CASE
            WHEN c.category_type = 'Expense' THEN t.amount
            ELSE 0
        END
    ) AS total_expenses,
    SUM(
        CASE
            WHEN c.category_type = 'Income' THEN t.amount
            WHEN c.category_type = 'Expense' THEN -t.amount
            ELSE 0
        END
    ) AS net_savings
FROM transactions AS t
JOIN categories AS c
    ON t.category_id = c.category_id
GROUP BY DATE_FORMAT(t.transaction_date, '%Y-%m')
ORDER BY month;
"""

BUDGET_VS_ACTUAL_QUERY = """
SELECT 
    DATE_FORMAT(B.budget_month, '%Y-%m') AS month,
    c.category_name,
    b.budget_amount,
    COALESCE(SUM(t.amount), 0) AS actual_spending,
    b.budget_amount - COALESCE(SUM(t.amount), 0) AS remaining_budget,
    CASE
        WHEN COALESCE(SUM(t.amount), 0) > b.budget_amount
            THEN 'Over Budget'
        WHEN COALESCE(SUM(t.amount), 0) = b.budget_amount
            THEN 'Budget Used'
        ELSE 'Within Budget'
    END AS budget_status
FROM budgets AS b
JOIN categories AS c
    ON b.category_id = c.category_id
LEFT JOIN transactions AS t
    ON b.category_id = t.category_id AND DATE_FORMAT(b.budget_month, '%Y-%m') = DATE_FORMAT(t.transaction_date, '%Y-%m')
GROUP BY B.budget_month, c.category_name, b.budget_amount
ORDER BY month, c.category_name;
"""

LARGEST_EXPENSES_QUERY = """
SELECT 
     t.transaction_date,
     t.transaction_id,
     c.category_name,
     t.amount,
     t.description,
     t.payment_method
     FROM transactions AS t
     JOIN categories AS c
        ON t.category_id = c.category_id
        WHERE c.category_type = 'Expense'
        ORDER BY t.amount DESC
        LIMIT 10;
"""


TRANSACTIONS_BY_DATE_RANGE_QUERY = """
SELECT
    t.transaction_date,
    c.category_name,
    t.amount,
    t.description,
    t.payment_method
FROM transactions AS t
JOIN categories AS c
    ON t.category_id = c.category_id
WHERE t.transaction_date BETWEEN %s AND %s
ORDER BY t.transaction_date, t.transaction_id;
"""

def get_financial_summary():
    connection = create_connection()
    cursor = connection.cursor(dictionary = True)

    try:
        cursor.execute(FINANCIAL_SUMMARY_QUERY)
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()


def get_expense_breakdown():
    connection = create_connection()
    cursor = connection.cursor(dictionary = True)

    try:
        cursor.execute(EXPENSE_BREAKDOWN_QUERY)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def get_monthly_financial_summary():
    connection = create_connection()
    cursor = connection.cursor(dictionary = True)
    
    try:
        cursor.execute(MONTHLY_FINANCIAL_SUMMARY_QUERY)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def get_budget_vs_actual():
    connection = create_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(BUDGET_VS_ACTUAL_QUERY)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def get_largest_expenses():
    connection = create_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(LARGEST_EXPENSES_QUERY)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def get_transactions_by_date_range(start_date, end_date):
    connection = create_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            TRANSACTIONS_BY_DATE_RANGE_QUERY,
            (start_date, end_date)
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def get_categories(category_type=None):
    if category_type not in (None, "Income", "Expense"):
        raise ValueError("Category type must be Income or Expense.")

    connection = create_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        if category_type is None:
            cursor.execute(
                """
                SELECT category_name
                FROM categories
                ORDER BY
                    CASE category_type
                        WHEN 'Income' THEN 0
                        ELSE 1
                    END,
                    category_name
                """
            )
        else:
            cursor.execute(
                """
                SELECT category_name
                FROM categories
                WHERE category_type = %s
                ORDER BY category_name
                """,
                (category_type,),
            )

        return [row["category_name"] for row in cursor.fetchall()]
    finally:
        cursor.close()
        connection.close()