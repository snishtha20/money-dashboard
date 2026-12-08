import pandas as pd

def filter_by_date(df, start_date, end_date):

    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)

    filtered_df = df[
        (df["Date"]>=start_date) &
        (df["Date"]<end_date + pd.Timedelta(days=1))
    ]
    return filtered_df

def filter_by_category(df, selected_options):

    filtered_df = df[df["Category"].isin(selected_options)]
    return filtered_df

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

def expense_by_category(df):
    expenses = df[df["Type"]=='expense']
    total_amount = expenses.groupby("Category")["Amount"].sum()
    expense_totals = total_amount.sort_values(ascending=False)
    return expense_totals

def income_by_source(df):
    income = df[df["Type"] == 'income']

    total_amount = income.groupby("Category")["Amount"].sum()
    income_totals = total_amount.sort_values(ascending= False)
    return income_totals

def top_expenses(df, n=3):
    n_largest = df[df["Type"] == "expense"].nlargest(n, columns="Amount")
    return n_largest

def avg_daily_spend(df, start_date, end_date):
    total_expense = df[df["Type"]=="expense"]["Amount"].sum()
    total_days = (end_date - start_date).days +1
    avg_spend = total_expense/total_days
    return avg_spend

def overall_totals(df):
    total_income = df[df["Type"] == "income"]["Amount"].sum()
    total_expense = df[df["Type"] == "expense"]["Amount"].sum()
    savings = total_income - total_expense
    return total_income, total_expense, savings

