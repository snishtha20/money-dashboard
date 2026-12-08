import pandas as pd
import pytest
import datetime
from datetime import date
from data_utils import load_and_clean, add_transaction
from metrics import filter_by_date, filter_by_category, income_by_source, monthly_summary, expense_by_category, top_expenses, avg_daily_spend, overall_totals

@pytest.fixture
def sample_data():
    test_df = pd.DataFrame(
        {
            "Date" : ["2026-09-04", "2026-09-05", "2026-09-25", "2026-09-26", "2026-09-27", "2026-09-28"],
            "Category" : ["Food", "Food", "Rent", "Salary", "Salary", "Freelancing"],
            "Type" : ["expense", "expense", "expense", "income", "income", "income"],
            "Amount" : [100, 200, 500, 1000, 1000, 500]
        }
    )
    test_df["Date"] = pd.to_datetime(test_df["Date"])
    test_df["Month"] = test_df['Date'].dt.strftime("%Y-%m")

    return test_df

@pytest.fixture
def empty_df(sample_data):
    return sample_data.iloc[0:0]

@pytest.fixture
def income_only_df(sample_data):
    return sample_data[sample_data["Type"] == "income"]

@pytest.fixture
def expense_only_df(sample_data):
    return sample_data[sample_data["Type"] == "expense"]

start_date = pd.to_datetime("2026-09-01")
end_date = pd.to_datetime("2026-09-30")

def test_monthly_summary_chronological_order():
    two_month_data = pd.DataFrame(
        {
            "Date" : ["2026-10-05", "2026-09-10"],
            "Category" : ["Food","Salary"],
            "Type" : ["expense", "income"],
            "Amount" : [200,1000]
        }
    )
    two_month_data["Date"] = pd.to_datetime(two_month_data["Date"])
    two_month_data['Month'] = two_month_data["Date"].dt.strftime("%Y-%m")
    monthly = monthly_summary(two_month_data)
    expected_months = ["2026-09", "2026-10"]
    assert list(monthly.index) == expected_months

def test_filter_by_date(sample_data):
    result1 = filter_by_date(sample_data, "2026-09-05", "2026-09-25")
    assert len(result1) ==2
    assert (result1["Date"] >= pd.Timestamp("2026-09-05")).all()
    assert (result1["Date"] <= pd.Timestamp("2026-09-25")).all()
    assert (result1["Date"] == pd.Timestamp("2026-09-05")).any()
    assert (result1["Date"] == pd.Timestamp("2026-09-25")).any()

def test_filter_by_date_no_matching_data(sample_data):
    date_result = filter_by_date(sample_data, "2026-06-05", "2026-06-25")
    assert date_result.empty

def test_filter_by_date_objects(sample_data):
    start_date = datetime.date(2026, 9, 5)
    end_date = datetime.date(2026, 9, 25)

    date_result = filter_by_date(sample_data, start_date, end_date)
    assert len(date_result) == 2

def test_filter_by_category_single(sample_data):
    selected_options1 = ["Food"]
    food_result = filter_by_category(sample_data, selected_options1)
    assert len(food_result) == 2
    assert (food_result["Category"] == "Food").all()

def test_filter_by_category_empty_list_returns_empty(sample_data):
    selected_options2 = []
    empty_result = filter_by_category(sample_data, selected_options2)
    assert empty_result.empty


def test_income_by_source(sample_data):
    income_result = income_by_source(sample_data)
    assert (income_result.index.isin(["Salary" , "Freelancing"])).all()
    assert income_result["Salary"] == 2000
    assert income_result["Freelancing"] == 500
    assert income_result.is_monotonic_decreasing


def test_monthly_summary_empty(empty_df):
    monthly = monthly_summary(empty_df)
    assert monthly.empty
    assert list(monthly.columns) == ["income", "expense", "Savings"]

def test_monthly_summary(sample_data):
    monthly = monthly_summary(sample_data)
    assert monthly. index[0] == "2026-09"
    assert monthly["income"].iloc[0] == 2500
    assert monthly["expense"].iloc[0] == 800
    assert monthly["Savings"].iloc[0] == 1700

def test_monthly_summary_income_only(income_only_df):
    monthly = monthly_summary(income_only_df)
    assert monthly["income"].iloc[0] == 2500
    assert monthly["expense"].iloc[0] == 0
    assert monthly["Savings"].iloc[0] == 2500

def test_monthly_summary_expense_only(expense_only_df):
    monthly = monthly_summary(expense_only_df)
    assert monthly["income"].iloc[0] == 0
    assert monthly["expense"].iloc[0] == 800
    assert monthly["Savings"].iloc[0] == -800

def test_expense_by_category_empty(empty_df):
    expense = expense_by_category(empty_df)
    assert expense.empty

def test_expense_by_category(sample_data):
    expense = expense_by_category(sample_data)
    assert len(expense) == 2
    assert expense.loc["Food"] == 300
    assert expense.loc["Rent"] == 500
    assert expense.is_monotonic_decreasing

def test_expense_by_category_income_only(income_only_df):
    expense = expense_by_category(income_only_df)
    assert expense.empty

def test_income_by_source_empty(empty_df):
    income = income_by_source(empty_df)
    assert income.empty

def test_income_by_source_expense_only(expense_only_df):
    income = income_by_source(expense_only_df)
    assert income.empty

def test_top_expenses_empty(empty_df):
    top_expense = top_expenses(empty_df)
    assert top_expense.empty

def test_top_expenses(sample_data):
    top_expense = top_expenses(sample_data)
    assert len(top_expense) ==3
    assert top_expense["Amount"].iloc[0] == 500
    assert top_expense["Amount"].iloc[1] == 200
    assert top_expense["Amount"].iloc[2] == 100


def test_avg_daily_spend_empty(empty_df):
    average = avg_daily_spend(empty_df, start_date, end_date)
    assert average == 0

def test_avg_daily_spend(sample_data):
    average = avg_daily_spend(sample_data, start_date, end_date)
    assert average == pytest.approx(800 / 30)

def test_overall_totals_empty(empty_df):
    totals = overall_totals(empty_df)
    assert tuple(totals) == (0,0,0)

def test_overall_totals(sample_data):
    totals = overall_totals(sample_data)
    assert tuple(totals) == (2500,800,1700)


def test_add_transaction(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date" : ["2026-12-01"],
            "Description": ["Bus fare"],
            "Category": ["Transportation"],
            "Amount": [50],
            "Type": ["expense"]
        }
    )
    initial_data.to_csv(test_file, index=False)
    add_transaction(test_file,"2026-12-08","Grocery shopping","food",500,"expense")
    updated_data = pd.read_csv(test_file)

    assert len(updated_data) ==2
    assert updated_data.loc[1, "Description"] == "Grocery shopping"
    assert updated_data.loc[1, "Category"] == "Food"
    assert updated_data.loc[1, "Amount"] == 500
    assert updated_data.loc[1, "Type"] == "expense"
    assert updated_data.loc[1, "Date"] == "08-12-2026"
    assert updated_data.loc[0, "Description"] == "Bus fare"
    assert updated_data.loc[0, "Amount"] == 50

def test_add_transaction_invalid_description(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "   ", "Food", 500, "expense"
    )

def test_add_transaction_invalid_category(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "Fruits", " ", 500, "expense"
    )

def test_add_transaction_nan_amount(tmp_path):
    test_file = tmp_path / "transactions.csv"
    pd.DataFrame(columns=["Date", "Description", "Category", "Amount", "Type"]).to_csv(
        test_file, index=False
    )

    with pytest.raises(ValueError, match="Amount must be a finite number"):
        add_transaction(test_file, "2026-12-08", "Lunch", "Food", float("nan"), "expense")

def test_add_transaction_infinite_amount(tmp_path):
    test_file = tmp_path / "transactions.csv"
    pd.DataFrame(columns=["Date", "Description", "Category", "Amount", "Type"]).to_csv(
        test_file, index=False
    )

    with pytest.raises(ValueError, match="Amount must be a finite number"):
        add_transaction(test_file, "2026-12-08", "Lunch", "Food", float("inf"), "expense")

def test_add_transaction_invalid_amount(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "Fruits", "Food", "abc", "expense"
    )

def test_add_transaction_zero_amount(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "Fruits", "Food", 0 , "expense"
    )

def test_add_transaction_negative_amount(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "Fruits", "Food", -100 , "expense"
    )

def test_add_transaction_invalid_type(tmp_path):
    test_file = tmp_path / "test_transactions.csv"
    initial_data = pd.DataFrame(
        {
            "Date": [],
            "Description": [],
            "Category": [],
            "Amount": [],
            "Type": []
        }
    )
    initial_data.to_csv(test_file, index=False)
    with pytest.raises(ValueError):
        add_transaction(
            test_file, "2026-12-08", "Fruits", "Food", 500 , "salary"
    )

def test_load_and_clean_preserves_duplicate_transactions(tmp_path):
    test_file = tmp_path / "test_transactions.csv"

    initial_data = pd.DataFrame(
        {
            "Date": ["01-12-2026", "01-12-2026"],
            "Description": ["Bus fare", "Bus fare"],
            "Category": ["Transportation", "Transportation"],
            "Amount": [50.0, 50.0],
            "Type": ["expense", "expense"]
        }
    )

    initial_data.to_csv(test_file, index=False)

    updated_data = load_and_clean(test_file)

    assert len(updated_data) == 2
    assert list(updated_data["Description"]) == ["Bus fare", "Bus fare"]
    assert list(updated_data["Amount"]) == [50.0, 50.0]


def test_add_transaction_load_and_clean_round_trip(tmp_path):
    test_file = tmp_path / "test_transactions.csv"

    initial_data = pd.DataFrame(
        {
            "Date": ["01-12-2026"],
            "Description": ["Bus fare"],
            "Category": ["Transportation"],
            "Amount": [50.0],
            "Type": ["expense"]
        }
    )

    initial_data.to_csv(test_file, index=False)

    add_transaction(
        test_file,
        "2026-12-08",
        "Grocery shopping",
        "food",
        500.0,
        "expense"
    )

    updated_data = load_and_clean(test_file)

    assert len(updated_data) == 2
    assert updated_data.loc[1, "Description"] == "Grocery shopping"
    assert updated_data.loc[1, "Category"] == "Food"
    assert updated_data.loc[1, "Amount"] == 500.0
    assert updated_data.loc[1, "Type"] == "expense"
    assert updated_data.loc[1, "Date"] == pd.Timestamp("2026-12-08")


def test_load_and_clean_sorts_dates_and_resets_index(tmp_path):
    test_file = tmp_path / "test_transactions.csv"

    test_data = pd.DataFrame({
        "Date": ["20-12-2026", "05-12-2026", "12-12-2026"],
        "Description": ["Dinner", "Bus fare", "Shopping"],
        "Category": ["Food", "Transportation", "Shopping"],
        "Amount": [300, 50, 200],
        "Type": ["expense", "expense", "expense"]
    })

    test_data.to_csv(test_file, index=False)

    result = load_and_clean(test_file)

    assert result["Date"].is_monotonic_increasing
    assert list(result.index) == [0, 1, 2]


def test_add_transaction_rounds_amount_to_two_decimal_places(tmp_path):
    test_file = tmp_path / "transactions.csv"

    initial_data = pd.DataFrame({
        "Date": [],
        "Description": [],
        "Category": [],
        "Amount": [],
        "Type": []
    })

    initial_data.to_csv(test_file, index=False)

    add_transaction(
        test_file,
        "2026-12-08",
        "Lunch",
        "Food",
        10.126,
        "expense"
    )

    saved_data = pd.read_csv(test_file)

    assert saved_data.loc[0, "Amount"] == 10.13

def test_add_transaction_empty_amount(tmp_path):
    test_file = tmp_path / "transactions.csv"

    pd.DataFrame(columns=[
        "Date", "Description", "Category", "Amount", "Type"
    ]).to_csv(test_file, index=False)

    with pytest.raises(ValueError, match="Amount is required"):
        add_transaction(
            test_file,
            "2026-12-08",
            "Lunch",
            "Food",
            None,
            "expense"
        )

def test_add_transaction_accepts_date_object(tmp_path):
    test_file = tmp_path / "transactions.csv"

    pd.DataFrame(columns=[
        "Date", "Description", "Category", "Amount", "Type"
    ]).to_csv(test_file, index=False)

    add_transaction(
        test_file,
        date(2026, 12, 8),
        "Lunch",
        "Food",
        150,
        "expense"
    )

    saved_data = pd.read_csv(test_file)

    assert saved_data.loc[0, "Date"] == "08-12-2026"