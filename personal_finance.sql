-- Legacy database setup, fictional demo records, and SQL analysis examples.
-- Run only against a fresh database. This script does not drop or delete data,
-- but its CREATE TABLE and INSERT statements are not safe to rerun.
create database personal_finance;
use personal_finance;

CREATE TABLE categories(
category_id int auto_increment primary key,
category_name varchar(50) not null unique,
category_type enum('Income','Expense')
);

CREATE TABLE transactions(
transaction_id int auto_increment primary key,
transaction_date date not null,
amount decimal(10,2) not null,
category_id int not null,
description varchar(250),
payment_method varchar(30),
FOREIGN KEY(category_id) references categories(category_id),
check (amount > 0) 
);
CREATE TABLE budgets(
budget_id int auto_increment primary key,
category_id int not null,
budget_month date not null,
budget_amount decimal(10,2) not null,
foreign key(category_id) references categories(category_id),
unique(category_id,budget_month),
check(budget_amount >= 0)
);

INSERT INTO categories (category_name, category_type)
VALUES
    ('Salary', 'Income'),
    ('Other Income', 'Income'),
    ('Food & Groceries', 'Expense'),
    ('Rent', 'Expense'),
    ('Transport', 'Expense'),
    ('Utilities', 'Expense'),
    ('Shopping', 'Expense'),
    ('Healthcare', 'Expense'),
    ('Entertainment', 'Expense'),
    ('Other Expenses', 'Expense');
    
    select * from categories;
    select category_type,count(*) as total_categories from categories group by category_type;
    select category_id,category_name,category_type from categories order by category_id;
    
    INSERT INTO transactions
    (transaction_date, amount, category_id,
     description, payment_method)
VALUES

-- January
('2025-01-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-01-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-01-05', 1800.00, 3, 'Groceries', 'UPI'),
('2025-01-08', 600.00, 5, 'Travel expenses', 'UPI'),
('2025-01-12', 900.00, 6, 'Electricity and utilities', 'UPI'),
('2025-01-18', 1500.00, 7, 'Clothing purchase', 'Card'),
('2025-01-25', 1200.00, 9, 'Movie and dining', 'UPI'),

-- February
('2025-02-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-02-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-02-05', 2200.00, 3, 'Groceries', 'UPI'),
('2025-02-09', 750.00, 5, 'Travel expenses', 'Cash'),
('2025-02-12', 1100.00, 6, 'Electricity and utilities', 'UPI'),
('2025-02-16', 800.00, 8, 'Medical expenses', 'UPI'),
('2025-02-23', 2500.00, 2, 'Freelance payment', 'Bank Transfer'),

-- March
('2025-03-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-03-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-03-06', 2500.00, 3, 'Groceries', 'UPI'),
('2025-03-10', 900.00, 5, 'Travel expenses', 'UPI'),
('2025-03-13', 950.00, 6, 'Electricity and utilities', 'UPI'),
('2025-03-19', 3200.00, 7, 'Shopping', 'Card'),
('2025-03-26', 500.00, 10, 'Miscellaneous expense', 'Cash'),

-- April
('2025-04-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-04-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-04-05', 1900.00, 3, 'Groceries', 'UPI'),
('2025-04-08', 650.00, 5, 'Travel expenses', 'UPI'),
('2025-04-12', 1200.00, 6, 'Electricity and utilities', 'UPI'),
('2025-04-17', 1400.00, 9, 'Entertainment', 'Card'),
('2025-04-24', 1800.00, 2, 'Freelance payment', 'Bank Transfer'),

-- May
('2025-05-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-05-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-05-06', 2800.00, 3, 'Groceries', 'UPI'),
('2025-05-09', 850.00, 5, 'Travel expenses', 'UPI'),
('2025-05-13', 1000.00, 6, 'Electricity and utilities', 'UPI'),
('2025-05-20', 1100.00, 8, 'Medical expenses', 'UPI'),
('2025-05-27', 2200.00, 7, 'Shopping', 'Card'),

-- June
('2025-06-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-06-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-06-05', 2300.00, 3, 'Groceries', 'UPI'),
('2025-06-09', 700.00, 5, 'Travel expenses', 'Cash'),
('2025-06-12', 1500.00, 6, 'Electricity and utilities', 'UPI'),
('2025-06-18', 1800.00, 9, 'Entertainment', 'Card'),
('2025-06-25', 3000.00, 2, 'Freelance payment', 'Bank Transfer'),

-- July
('2025-07-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-07-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-07-05', 2600.00, 3, 'Groceries', 'UPI'),
('2025-07-08', 950.00, 5, 'Travel expenses', 'UPI'),
('2025-07-12', 1300.00, 6, 'Electricity and utilities', 'UPI'),
('2025-07-19', 4500.00, 7, 'Seasonal shopping', 'Card'),
('2025-07-26', 900.00, 10, 'Miscellaneous expense', 'Cash'),

-- August
('2025-08-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-08-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-08-06', 2100.00, 3, 'Groceries', 'UPI'),
('2025-08-09', 800.00, 5, 'Travel expenses', 'UPI'),
('2025-08-13', 1050.00, 6, 'Electricity and utilities', 'UPI'),
('2025-08-18', 950.00, 8, 'Medical expenses', 'UPI'),
('2025-08-24', 2000.00, 2, 'Freelance payment', 'Bank Transfer'),

-- September
('2025-09-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-09-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-09-05', 2400.00, 3, 'Groceries', 'UPI'),
('2025-09-08', 750.00, 5, 'Travel expenses', 'UPI'),
('2025-09-12', 1150.00, 6, 'Electricity and utilities', 'UPI'),
('2025-09-20', 1700.00, 9, 'Entertainment', 'Card'),
('2025-09-27', 1200.00, 7, 'Shopping', 'Card'),

-- October
('2025-10-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-10-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-10-05', 2700.00, 3, 'Groceries', 'UPI'),
('2025-10-09', 900.00, 5, 'Travel expenses', 'UPI'),
('2025-10-12', 1250.00, 6, 'Electricity and utilities', 'UPI'),
('2025-10-18', 3500.00, 7, 'Festive shopping', 'Card'),
('2025-10-26', 2500.00, 2, 'Freelance payment', 'Bank Transfer'),

-- November
('2025-11-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-11-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-11-05', 2900.00, 3, 'Groceries', 'UPI'),
('2025-11-08', 850.00, 5, 'Travel expenses', 'UPI'),
('2025-11-12', 1100.00, 6, 'Electricity and utilities', 'UPI'),
('2025-11-19', 4200.00, 7, 'Festive shopping', 'Card'),
('2025-11-25', 1600.00, 9, 'Entertainment', 'UPI'),

-- December
('2025-12-01', 30000.00, 1, 'Monthly salary', 'Bank Transfer'),
('2025-12-02', 10000.00, 4, 'Monthly rent', 'Bank Transfer'),
('2025-12-05', 3200.00, 3, 'Groceries', 'UPI'),
('2025-12-09', 1000.00, 5, 'Travel expenses', 'UPI'),
('2025-12-12', 1400.00, 6, 'Electricity and utilities', 'UPI'),
('2025-12-18', 5000.00, 7, 'Year-end shopping', 'Card'),
('2025-12-24', 2000.00, 9, 'Holiday entertainment', 'Card');

select count(*) as total_transactions from transactions;
select min(transaction_date) as first_transaction,
max(transaction_date) as last_transaction
from transactions;


SELECT
    t.transaction_date,
    t.amount,
    c.category_name,
    c.category_type,
    t.description,
    t.payment_method
FROM transactions AS t
JOIN categories AS c
    ON t.category_id = c.category_id
ORDER BY t.transaction_date;

INSERT INTO budgets
    (category_id, budget_month, budget_amount)
VALUES

-- January 2025
(3, '2025-01-01', 4000.00),
(4, '2025-01-01', 10000.00),
(5, '2025-01-01', 1500.00),
(6, '2025-01-01', 1200.00),
(7, '2025-01-01', 2500.00),
(8, '2025-01-01', 1500.00),
(9, '2025-01-01', 1800.00),
(10, '2025-01-01', 1000.00),

-- February 2025
(3, '2025-02-01', 4500.00),
(4, '2025-02-01', 10000.00),
(5, '2025-02-01', 1600.00),
(6, '2025-02-01', 1300.00),
(7, '2025-02-01', 3000.00),
(8, '2025-02-01', 1200.00),
(9, '2025-02-01', 2000.00),
(10, '2025-02-01', 1200.00),

-- March 2025
(3, '2025-03-01', 4200.00),
(4, '2025-03-01', 10000.00),
(5, '2025-03-01', 1700.00),
(6, '2025-03-01', 1400.00),
(7, '2025-03-01', 2800.00),
(8, '2025-03-01', 1600.00),
(9, '2025-03-01', 2200.00),
(10, '2025-03-01', 1000.00);


SELECT
    b.budget_id,
    b.budget_month,
    c.category_name,
    b.budget_amount
FROM budgets AS b
JOIN categories AS c
    ON b.category_id = c.category_id
ORDER BY b.budget_month, c.category_name;

SELECT COUNT(*) AS total_budgets
FROM budgets;


-- 1. Overall Financial Summary

SELECT
    SUM(
        CASE WHEN c.category_type = 'Income'
        THEN t.amount ELSE 0 END
    ) AS total_income,

    SUM(
        CASE WHEN c.category_type = 'Expense'
        THEN t.amount ELSE 0 END
    ) AS total_expenses,

    SUM(
        CASE WHEN c.category_type = 'Income'
        THEN t.amount
        WHEN c.category_type = 'Expense'
        THEN -t.amount
        ELSE 0 END
    ) AS net_savings

FROM transactions AS t
JOIN categories AS c
    ON t.category_id = c.category_id;



-- 2. Expense Breakdown by Category

SELECT
    c.category_name,
    SUM(t.amount) AS total_spent,
    COUNT(t.transaction_id) AS transaction_count,
    ROUND(AVG(t.amount), 2) AS average_transaction

FROM transactions AS t
JOIN categories AS c
    ON t.category_id = c.category_id

WHERE c.category_type = 'Expense'

GROUP BY c.category_id, c.category_name
ORDER BY total_spent DESC;



-- Monthly Financial Summary

SELECT
    DATE_FORMAT(t.transaction_date, '%Y-%m') AS month,

    SUM(
        CASE
            WHEN c.category_type = 'Income'
            THEN t.amount
            ELSE 0
        END
    ) AS total_income,

    SUM(
        CASE
            WHEN c.category_type = 'Expense'
            THEN t.amount
            ELSE 0
        END
    ) AS total_expenses,

    SUM(
        CASE
            WHEN c.category_type = 'Income'
            THEN t.amount
            WHEN c.category_type = 'Expense'
            THEN -t.amount
            ELSE 0
        END
    ) AS net_savings

FROM transactions AS t

JOIN categories AS c
    ON t.category_id = c.category_id

GROUP BY DATE_FORMAT(t.transaction_date, '%Y-%m')
ORDER BY month;



-- 4. Budget vs Actual Spending

SELECT
    DATE_FORMAT(b.budget_month, '%Y-%m') AS month,
    c.category_name,
    b.budget_amount,
    COALESCE(SUM(t.amount), 0) AS actual_spending,

    b.budget_amount -
        COALESCE(SUM(t.amount), 0) AS remaining_budget,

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
    ON t.category_id = b.category_id
    AND t.transaction_date >= b.budget_month
    AND t.transaction_date <
        DATE_ADD(b.budget_month, INTERVAL 1 MONTH)

GROUP BY
    b.budget_id,
    b.budget_month,
    c.category_name,
    b.budget_amount

ORDER BY b.budget_month, c.category_name;


-- 5. Largest Expenses

SELECT
    t.transaction_date,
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



-- 6. Monthly Spending by Category

SELECT
    DATE_FORMAT(t.transaction_date, '%Y-%m') AS month,
    c.category_name,
    SUM(t.amount) AS total_spent

FROM transactions AS t

JOIN categories AS c
    ON t.category_id = c.category_id

WHERE c.category_type = 'Expense'

GROUP BY
    DATE_FORMAT(t.transaction_date, '%Y-%m'),
    c.category_id,
    c.category_name

ORDER BY
    month,
    total_spent DESC;




-- 7. Data Validation

SELECT
    COUNT(*) AS total_transactions,
    MIN(transaction_date) AS first_transaction,
    MAX(transaction_date) AS last_transaction
FROM transactions;

SELECT COUNT(*) AS total_categories
FROM categories;

SELECT COUNT(*) AS total_budget_records
FROM budgets;

select * from transactions;