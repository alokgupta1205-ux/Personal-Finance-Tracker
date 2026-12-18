-- Primary schema setup for the Streamlit analyzer.
-- Run once against a fresh MySQL setup. This script creates the database,
-- tables, and standard categories; it does not drop tables or insert demo
-- transactions or budgets.
create database PERSONAL_FINANCE_ANALYZER;
USE PERSONAL_FINANCE_ANALYZER;

CREATE TABLE categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL UNIQUE,
    category_type ENUM('Income', 'Expense')
);

CREATE TABLE transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_date DATE NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    category_id INT NOT NULL,
    description VARCHAR(250),
    payment_method VARCHAR(30),
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    CHECK (amount > 0)
);

CREATE TABLE budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    budget_month DATE NOT NULL,
    budget_amount DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    UNIQUE (category_id, budget_month),
    CHECK (budget_amount >= 0)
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
