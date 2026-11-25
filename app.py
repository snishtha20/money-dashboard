import streamlit as st
import pandas as pd
from data_utils import load_and_clean
from metrics import (monthly_summary, spending_by_category, avg_daily_spend, top_expenses, overall_totals)

st.set_page_config(page_title="Money Dashboard", layout="wide")
st.title("Money Dashboard")

@st.cache_data
def load_data():
    df = load_and_clean('data/transactions.csv')
    return df

df = load_data()
# st.dataframe(df)

income, expense, savings = overall_totals(df)
average_daily_spend = avg_daily_spend(df)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Income", f"₹{income:,}")
col2.metric("Total Expenses", f"₹{expense:,}")
col3.metric("Net Savings", f"₹{savings:,}")
col4.metric("Average Daily Spend", f"₹{average_daily_spend:.2f}")

left, right = st.columns(2)

category_totals = spending_by_category(df)
left.subheader("Spending by Category")
left.bar_chart(category_totals, sort=False)

monthly_totals = monthly_summary(df)
st.subheader("Monthly financial summary")
st.dataframe(monthly_totals)

right.subheader("Monthly Income vs Expenses")
right.bar_chart(monthly_totals[["income", "expense"]], stack=False)

n = 5
cols = ["Date", "Description", "Category","Amount"] 
st.subheader(f"Top {n} Expenses")
top_expense = top_expenses(df, n)
top_expense = top_expense.copy()
top_expense["Date"] = pd.to_datetime(top_expense["Date"]).dt.strftime("%d-%m-%Y")
st.dataframe(top_expense[cols], hide_index=True)