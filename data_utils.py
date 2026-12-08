import pandas as pd
import math

def load_and_clean(path):
    df = pd.read_csv(path)

    df['Date'] = pd.to_datetime(df['Date'], format= '%d-%m-%Y')
    df = df.sort_values(by="Date", ascending=True)
    df = df.reset_index(drop=True)

    df['Category'] = df['Category'].str.strip().str.title()
    df['Type'] = df['Type'].str.strip().str.lower()

    df["Month"] = df['Date'].dt.strftime("%Y-%m")

    return df

def add_transaction(path, date, description, category, amount, transaction_type):

    if not description.strip():
        raise ValueError("Description cannot be empty")

    if not category.strip():
        raise ValueError("Category cannot be empty")
    if amount is None:
        raise ValueError("Amount is required")
    try:
        amount = pd.to_numeric(amount)

    except (ValueError, TypeError):
        raise ValueError("Amount must be a valid number")

    if not math.isfinite(amount):
        raise ValueError("Amount must be a finite number")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    amount = round(amount, 2)

    if transaction_type.strip().lower() not in ["income", "expense"]:
        raise ValueError("Invalid transaction type")


    date = pd.to_datetime(date).strftime("%d-%m-%Y")
    description = description.strip()
    category = " ".join(category.split()).title()
    transaction_type = " ".join(transaction_type.split()).lower()

    new_transaction = pd.DataFrame(
        {
            "Date" : [date],
            "Description": [description],
            "Category": [category],
            "Amount": [amount],
            "Type": [transaction_type]
        }
    )

    existing_data = pd.read_csv(path)
    updated_data = pd.concat([existing_data, new_transaction], ignore_index=True)
    updated_data.to_csv(path, index=False)

    return True
