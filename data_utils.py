import pandas as pd

def load_and_clean(path):
    df = pd.read_csv(path)

    df['Date'] = pd.to_datetime(df['Date'], format= '%d-%m-%Y')
    df = df.sort_values(by="Date", ascending=True)

    df['Category'] = df['Category'].str.strip().str.title()
    df['Type'] = df['Type'].str.strip().str.lower()

    df = df.drop_duplicates().reset_index(drop=True)

    df["Month"] = df['Date'].dt.strftime("%Y-%m")

    return df
