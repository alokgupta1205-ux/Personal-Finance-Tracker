import pandas as pd
import plotly.express as px


def _style_figure(figure, height):
    figure.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=16, r=16, t=28, b=16),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return figure


def plot_monthly_income_expenses(monthly_data):
    if monthly_data.empty:
        raise ValueError("No monthly data available to plot.")

    plot_data = monthly_data.copy()
    amount_columns = ["total_income", "total_expenses"]

    for column in amount_columns:
        plot_data[column] = pd.to_numeric(
            plot_data[column],
            errors="coerce",
        )

    plot_data = plot_data.dropna(subset=amount_columns)
    if plot_data.empty:
        raise ValueError("No valid monthly amounts available to plot.")

    chart_data = plot_data.melt(
        id_vars="month",
        value_vars=amount_columns,
        var_name="type",
        value_name="amount",
    )
    chart_data["type"] = chart_data["type"].replace({
        "total_income": "Income",
        "total_expenses": "Expenses",
    })

    figure = px.bar(
        chart_data,
        x="month",
        y="amount",
        color="type",
        barmode="group",
        color_discrete_map={
            "Income": "#168C78",
            "Expenses": "#D96C4A",
        },
        labels={"month": "Month", "amount": "Amount", "type": ""},
        category_orders={"month": plot_data["month"].tolist()},
    )
    figure.update_yaxes(tickformat=",.0f")
    return _style_figure(figure, 330)


def plot_category_expenses(expense_data):
    if expense_data.empty:
        raise ValueError("No expense category data available to plot.")

    plot_data = expense_data.copy()
    plot_data["total_spent"] = pd.to_numeric(
        plot_data["total_spent"],
        errors="coerce",
    )
    plot_data = plot_data.dropna(subset=["total_spent"])
    plot_data = plot_data.sort_values("total_spent", ascending=True)

    if plot_data.empty:
        raise ValueError("No valid expense amounts available to plot.")

    figure = px.bar(
        plot_data,
        x="total_spent",
        y="category_name",
        orientation="h",
        color_discrete_sequence=["#3C7D91"],
        labels={
            "total_spent": "Total spent",
            "category_name": "Category",
        },
    )
    figure.update_xaxes(tickformat=",.0f")
    return _style_figure(figure, 330)


def plot_monthly_savings(monthly_data):
    if monthly_data.empty:
        raise ValueError("No monthly data available to plot.")

    plot_data = monthly_data.copy()
    plot_data["net_savings"] = pd.to_numeric(
        plot_data["net_savings"],
        errors="coerce",
    )
    plot_data = plot_data.dropna(subset=["net_savings"])

    if plot_data.empty:
        raise ValueError("No valid savings amounts available to plot.")

    plot_data["result"] = plot_data["net_savings"].apply(
        lambda amount: "Positive" if amount >= 0 else "Negative"
    )

    figure = px.bar(
        plot_data,
        x="month",
        y="net_savings",
        color="result",
        color_discrete_map={
            "Positive": "#168C78",
            "Negative": "#D96C4A",
        },
        labels={
            "month": "Month",
            "net_savings": "Net savings",
            "result": "",
        },
        category_orders={"month": plot_data["month"].tolist()},
    )
    figure.add_hline(y=0, line_color="#777777", line_width=1)
    figure.update_yaxes(tickformat=",.0f")
    return _style_figure(figure, 360)


def plot_budget_vs_actual(budget_data, month):
    if budget_data.empty:
        raise ValueError("No budget data available to plot.")

    plot_data = budget_data[budget_data["month"] == month].copy()
    if plot_data.empty:
        raise ValueError(f"No budget data found for {month}.")

    amount_columns = ["budget_amount", "actual_spending"]
    for column in amount_columns:
        plot_data[column] = pd.to_numeric(
            plot_data[column],
            errors="coerce",
        )

    plot_data = plot_data.dropna(subset=amount_columns)
    if plot_data.empty:
        raise ValueError("No valid budget amounts available to plot.")

    chart_data = plot_data.melt(
        id_vars="category_name",
        value_vars=amount_columns,
        var_name="type",
        value_name="amount",
    )
    chart_data["type"] = chart_data["type"].replace({
        "budget_amount": "Budget",
        "actual_spending": "Actual",
    })

    figure = px.bar(
        chart_data,
        x="amount",
        y="category_name",
        color="type",
        barmode="group",
        orientation="h",
        color_discrete_map={
            "Budget": "#3C7D91",
            "Actual": "#D9894A",
        },
        labels={
            "amount": "Amount",
            "category_name": "Category",
            "type": "",
        },
        category_orders={
            "category_name": plot_data["category_name"].tolist()
        },
    )
    figure.update_xaxes(tickformat=",.0f")
    return _style_figure(figure, 360)