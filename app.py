import streamlit as st
import pandas as pd
from datetime import date
from data_utils import load_and_clean, add_transaction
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
max_date = max(df["Date"].max().date(), date.today())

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

# ==========================================
# 5. DASHBOARD TABS
# ==========================================

overview_tab, income_tab, expenses_tab, add_transaction_tab = st.tabs(
    ["Overview", "Income", "Expenses", "Add Transaction"]
)


# ==========================================
# 6. OVERVIEW METRICS
# ==========================================

with overview_tab:

    if filtered_df.empty:
        st.warning("No transactions found for the selected date range.")
    else:
        income, expense, savings = overall_totals(filtered_df)

        average_daily_spend = avg_daily_spend(
            filtered_df, start_date, end_date
        )

        col1, col2, col3, col4 = st.columns(4)

        savings_display = (
            f"-₹{abs(savings):,.2f}" if savings < 0 else f"₹{savings:,.2f}"
        )
        col1.metric("Total Income", f"₹{income:,.2f}")
        col2.metric("Total Expenses", f"₹{expense:,.2f}")
        col3.metric("Net Savings", savings_display)
        col4.metric("Average Daily Spend", f"₹{average_daily_spend:,.2f}")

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
    monthly_income_totals = monthly_summary(filtered_df)
    if income_source.empty:
        st.info("No income in this period")

    else:
        st.subheader("Monthly Income")
        st.bar_chart(monthly_income_totals["income"], stack=False)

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

            top_expense["Amount"] = top_expense["Amount"].map(
                lambda amount: f"₹{amount:,.2f}"
            )
            st.dataframe(top_expense[cols], hide_index=True)


# ==========================================
# 9. ADD TRANSACTION
# ==========================================

with add_transaction_tab:

    st.subheader("Add a New Transaction")
    st.write("Enter the details below to record a new income or expense.")

    # Initialize form counter
    if "form_key" not in st.session_state:
        st.session_state["form_key"] = 0

    # Add Transaction Form
    with st.form("add_transaction_form", clear_on_submit=False):

        transaction_date = st.date_input(
            "Date",
            value=date.today(),
            max_value=date.today(),
            format="DD/MM/YYYY",
            key=f"date_{st.session_state['form_key']}"
        )

        description = st.text_input(
            "Description",
            key=f"description_{st.session_state['form_key']}"
        )

        category = st.text_input(
            "Category",
            key=f"category_{st.session_state['form_key']}"
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            value=None,
            step=0.50,
            placeholder="Enter amount",
            key=f"amount_{st.session_state['form_key']}"
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["expense", "income"],
            key=f"type_{st.session_state['form_key']}"
        )

        submitted = st.form_submit_button("Add Transaction")

    if submitted:
        try:
            add_transaction(
                "data/transactions.csv",
                transaction_date,
                description,
                category,
                amount,
                transaction_type
            )

            st.session_state["transaction_added"] = True

            # Change widget keys to reset the form
            st.session_state["form_key"] += 1

            load_data.clear()
            st.rerun()

        except ValueError as error:
            st.error(str(error))


    if st.session_state.pop("transaction_added", False):
        st.success("Transaction added successfully!")
