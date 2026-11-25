from data_utils import load_and_clean
df = load_and_clean('data/transactions.csv')

# print(df.dtypes)
# print(df.head())
# df.info()
# print("Total number of rows:", len(df))
# total_income = df[df["Type"] == 'Income']['Amount'].sum()
# print("Total Income:", total_income)
# total_expense=df[df["Type"] == 'Expense']['Amount'].sum()
# print("Total Expense:", total_expense)
# print("Balance:", total_income-total_expense)
# print(df["Month"])

# print(df.iloc[18:])


from metrics import monthly_summary, spending_by_category, top_expenses, avg_daily_spend
monthly = monthly_summary(df)
print(monthly)

category_summary = spending_by_category(df)
print(category_summary)

top_expense = top_expenses(df, 3)
print(top_expense)

avg_spend = avg_daily_spend(df)
print(avg_spend)