
# Database Schema

## Database Name

`personal_finance`

## 1. Categories Table

Table name: `categories`

Purpose: Stores the available income and expense categories.

| Column | Data Type | Description |
|---|---|---|
| category_id | INT | Primary key |
| category_name | VARCHAR(50) | Name of the category |
| category_type | ENUM | Income or Expense |

## 2. Transactions Table

Table name: `transactions`

Purpose: Stores individual financial transactions.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INT | Primary key |
| transaction_date | DATE | Date of transaction |
| amount | DECIMAL(10,2) | Transaction amount |
| category_id | INT | Foreign key to categories |
| description | VARCHAR(255) | Transaction details |
| payment_method | VARCHAR(30) | Payment method |

## 3. Budgets Table

Table name: `budgets`

Purpose: Stores planned monthly spending limits.

| Column | Data Type | Description |
|---|---|---|
| budget_id | INT | Primary key |
| category_id | INT | Foreign key to categories |
| budget_month | DATE | First day of the budget month |
| budget_amount | DECIMAL(10,2) | Planned spending amount |

## Relationships

- One category can be associated with many transactions.
- One category can have budgets for multiple months.
- Each transaction references one category.
- Each budget references one category.

## Design Notes

- Transaction amounts are stored as positive values.
- Transaction type is determined by the associated category.
- Monetary amounts use DECIMAL to preserve precision.
- Budget months are represented using the first day
  of the relevant month.
