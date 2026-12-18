from datetime import date
import streamlit as st
from python.data_entry import add_transaction, save_budget
from python.queries import get_categories

from python.data_processing import (
    prepare_budget_comparison,
    prepare_expense_breakdown,
    prepare_financial_summary,
    prepare_monthly_summary,
)
from python.queries import (
    get_budget_vs_actual,
    get_expense_breakdown,
    get_financial_summary,
    get_monthly_financial_summary,
)
from python.visualizations import (
    plot_budget_vs_actual,
    plot_category_expenses,
    plot_monthly_income_expenses,
    plot_monthly_savings,
)


st.set_page_config(
    page_title="Personal Finance Analyzer",
    layout="wide",
)

@st.dialog("Add transaction")
def show_transaction_dialog(categories):
    if not categories:
        st.warning("No categories are available in this database.")
        return

    with st.form("add_transaction_form"):
        transaction_date = st.date_input(
            "Transaction date",
            value=date.today(),
        )
        amount = st.number_input(
            "Amount",
            min_value=0.0,
            value=0.0,
            step=0.01,
            format="%.2f",
        )
        category_name = st.selectbox(
            "Category",
            categories,
            index=None,
            placeholder="Choose a category",
        )
        description = st.text_input("Description")
        payment_choice = st.selectbox(
            "Payment method",
            ["Cash","Card","UPI","Bank Transfer","Other"]
        )
        other_payment_method = st.text_input(
            "If you selected Other,enter the payment method here"
        )

        submitted = st.form_submit_button(
            "Save transaction",
            type="primary",
        )

    if submitted:
        if category_name is None:
            st.error("Choose a category.")
            return

        if amount <= 0:
            st.error("Amount must be greater than zero.")
            return

        if payment_choice == "Other":
            payment_method = other_payment_method.strip()
            if not payment_method:
                st.error("Enter the other payment method")
                return
        else:
            payment_method = payment_choice

        try:
            transaction_id = add_transaction(
                transaction_date,
                amount,
                category_name,
                description,
                payment_method,
            )
        except Exception as error:
            st.error(f"Could not save transaction: {error}")
        else:
            st.success(f"Transaction saved with ID {transaction_id}.")
            st.rerun()

@st.dialog("Set monthly budget")
def show_budget_dialog(expense_categories):
    if not expense_categories:
        st.warning("No expense categories are available.")
        return

    with st.form("set_budget_form"):
        budget_month = st.date_input(
            "Budget month",
            value=date.today().replace(day=1),
        )
        category_name = st.selectbox(
            "Expense category",
            expense_categories,
            index=None,
            placeholder="Choose a category",
        )
        budget_amount = st.number_input(
            "Budget amount",
            min_value=0.0,
            value=0.0,
            step=0.01,
            format="%.2f",
        )

        submitted = st.form_submit_button(
            "Save budget",
            type="primary",
        )

    if submitted:
        if category_name is None:
            st.error("Choose an expense category.")
            return

        try:
            save_budget(budget_month, budget_amount, category_name)
        except Exception as error:
            st.error(f"Could not save budget: {error}")
        else:
            st.success("Budget saved.")
            st.rerun()

st.title("Personal Finance Analyzer")
st.write("Financial overview")


try:
    summary_data = prepare_financial_summary(get_financial_summary())
    monthly_data = prepare_monthly_summary(
        get_monthly_financial_summary()
    )
    expense_data = prepare_expense_breakdown(
        get_expense_breakdown()
    )
    budget_data = prepare_budget_comparison(get_budget_vs_actual())
    categories = get_categories()
    expense_categories = get_categories("Expense")
except Exception as error:
    st.error(f"Could not load dashboard data: {error}")
    st.stop()

if st.button("Add Transaction", type = "primary"):
    show_transaction_dialog(categories)

if summary_data.empty:
    st.info("No financial summary is available.")
else:
    summary = summary_data.iloc[0]

    income_column, expenses_column, savings_column = st.columns(3)

    income_column.metric(
        "Total income",
        f"{float(summary['total_income'] or 0):,.2f}",
    )
    expenses_column.metric(
        "Total expenses",
        f"{float(summary['total_expenses'] or 0):,.2f}",
    )
    savings_column.metric(
        "Net savings",
        f"{float(summary['net_savings'] or 0):,.2f}",
    )
overview_tab, savings_tab, budget_tab = st.tabs(
    ["Overview", "Savings", "Budgets"]
)

with overview_tab:
    monthly_column, category_column = st.columns(2)

    with monthly_column:
        if monthly_data.empty:
            st.info("No monthly data is available.")
        else:
            figure = plot_monthly_income_expenses(monthly_data)
            st.plotly_chart(
                figure,
                use_container_width=True,
                config={"displayModeBar": False},
            )

    with category_column:
        if expense_data.empty:
            st.info("No expense category data is available.")
        else:
            figure = plot_category_expenses(expense_data)
            st.plotly_chart(
                figure,
                use_container_width=True,
                config={"displayModeBar": False},
            )

with savings_tab:
    if monthly_data.empty:
        st.info("No monthly savings data is available.")
    else:
        figure = plot_monthly_savings(monthly_data)
        st.plotly_chart(
            figure,
            use_container_width=True,
            config={"displayModeBar": False},
        )

with budget_tab:
    
    if st.button("Set or update budget", type="primary"):
        show_budget_dialog(expense_categories)

    if budget_data.empty:
        st.info("No budget data is available.")
    else:
        budget_months = sorted(
            budget_data["month"].dropna().unique().tolist()
        )

        if not budget_months:
            st.info("No budget months are available.")
            
        else:
            selected_month = st.selectbox(
                "Budget month",
                budget_months
            )
        
            figure = plot_budget_vs_actual(
                budget_data,
                selected_month,
            )
            st.plotly_chart(
                figure,
                use_container_width=True,
                config={"displayModeBar": False},
            )
