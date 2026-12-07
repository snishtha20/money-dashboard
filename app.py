import streamlit as st
import pandas as pd

from data_utils import load_and_clean
from metrics import (
    monthly_summary,
    expense_by_category,
    avg_daily_spend,
    top_expenses,
    overall_totals,
    filter_by_date,
    filter_by_category,
    income_by_source
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(page_title="Money Dashboard", layout="wide")

st.title("Money Dashboard")
st.write(
    "Track your income, expenses, and savings "
    "through an interactive financial overview."
)


# ==========================================
# 2. DATA LOADING
# ==========================================

@st.cache_data
def load_data():
    df = load_and_clean('data/transactions.csv')
    return df


df = load_data()

# ==========================================
# 3. DATE FILTERS
# ==========================================

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

st.subheader("Filter Transactions")

date_left, date_center, date_right = st.columns([1, 3, 1])

with date_center:
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=min_date,
            min_value=min_date,
            max_value=max_date,
            format="DD/MM/YYYY",
            key="start_date"
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=max_date,
            min_value=min_date,
            max_value=max_date,
            format="DD/MM/YYYY",
            key="end_date"
        )


# ==========================================
# 4. FILTERED DATA
# ==========================================

if start_date > end_date:
    st.error("Start date cannot be later than end date.")
    st.stop()

filtered_df = filter_by_date(df, start_date, end_date)

formatted_start_date = start_date.strftime("%d %b %Y")
formatted_end_date = end_date.strftime("%d %b %Y")

st.caption(
    f"Showing transactions from {formatted_start_date} to {formatted_end_date} "
    f"· {len(filtered_df)} transactions"
)

if filtered_df.empty:
    st.warning("No transactions found for selected filters.")
    st.stop()


# ==========================================
# 5. DASHBOARD TABS
# ==========================================

overview_tab, income_tab, expenses_tab = st.tabs(
    ["Overview", "Income", "Expenses"]
)


# ==========================================
# 6. OVERVIEW METRICS
# ==========================================

with overview_tab:
    income, expense, savings = overall_totals(filtered_df)

    average_daily_spend = avg_daily_spend(
        filtered_df, start_date, end_date
    )

    col1, col2, col3, col4 = st.columns(4)

    savings_display = (
        f"-₹{abs(savings):,}" if savings < 0 else f"₹{savings:,}"
    )
    col1.metric("Total Income", f"₹{income:,}")
    col2.metric("Total Expenses", f"₹{expense:,}")
    col3.metric("Net Savings", savings_display)
    col4.metric("Average Daily Spend", f"₹{average_daily_spend:.2f}")

    monthly_totals = monthly_summary(filtered_df)

    st.subheader("Monthly Financial Summary")
    st.dataframe(monthly_totals)

    st.subheader("Monthly Income vs Expenses")
    st.bar_chart(monthly_totals[["income", "expense"]], stack=False)



# ==========================================
# 7. INCOME ANALYSIS
# ==========================================

with income_tab:

    income_source = income_by_source(filtered_df)

    if income_source.empty:
        st.info("No income in this period")

    else:
        st.subheader("Monthly Income")
        st.bar_chart(monthly_totals["income"], stack=False)

        st.subheader("Income Source")
        st.bar_chart(income_source, sort=False)

# ==========================================
# 8. EXPENSE ANALYSIS
# ==========================================

with expenses_tab:

    expense_df = filtered_df[filtered_df["Type"] == "expense"]

    if expense_df.empty:
        st.info("No expenses in this period")

    else:
        expense_categories = expense_df["Category"].unique()

        selected_categories = st.multiselect(
            label="Select expenses",
            options=expense_categories,
            default=expense_categories
        )

        if not selected_categories:
            warning_left, warning_center, warning_right = st.columns([1, 2, 1])

            with warning_center:
                st.warning(
                    "**No expense categories selected.**\n\n"
                    "Please select at least one category to view your expenses.",
                    icon=":material/info:"
                )

        else:
            selected_categories_df = filter_by_category(expense_df, selected_categories)

            category_totals = expense_by_category(selected_categories_df)

            monthly_expense_totals = monthly_summary(selected_categories_df)

            st.subheader("Monthly Expenses")
            st.bar_chart(monthly_expense_totals["expense"], stack=False)

            st.subheader("Spending by Category")
            st.bar_chart(category_totals, sort=False)

            n = 5
            cols = ["Date", "Description", "Category", "Amount"]

            st.subheader(f"Top {n} Expenses")

            top_expense = top_expenses(selected_categories_df, n)
            top_expense = top_expense.copy()

            top_expense["Date"] = (
                pd.to_datetime(top_expense["Date"]).dt.strftime("%d %b %Y")
            )

            st.dataframe(top_expense[cols], hide_index=True)
