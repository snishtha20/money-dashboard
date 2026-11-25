import pandas as pd

def monthly_summary(df):
    month = pd.pivot_table(
        df,
        index = "Month",
        columns = "Type",
        values = "Amount",
        aggfunc = 'sum',
        fill_value = 0
    )
    month = month.reindex(columns=["income", "expense"], fill_value=0)
    month["Savings"] = month['income']-month['expense']
    return month

def spending_by_category(df):
    expenses = df[df["Type"]=='expense']
    total_amount = expenses.groupby("Category")["Amount"].sum()
    category_totals = total_amount.sort_values(ascending=False)
    return category_totals

def top_expenses(df, n=3):
    n_largest = df[df["Type"] == "expense"].nlargest(n, columns="Amount")
    return n_largest

def avg_daily_spend(df):
    total_expense = df[df["Type"]=="expense"]["Amount"].sum()
    first_date = df["Date"].min()
    last_date = df["Date"].max()
    total_days = (last_date - first_date).days +1
    avg_spend = total_expense/total_days
    return avg_spend

def overall_totals(df):
    total_income = df[df["Type"] == "income"]["Amount"].sum()
    total_expense = df[df["Type"] == "expense"]["Amount"].sum()
    savings = total_income - total_expense
    return total_income, total_expense, savings

