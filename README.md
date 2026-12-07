# 💰 Money Dashboard

<h1 align="center">Money Dashboard</h1>

<p align="center">
  An interactive personal finance dashboard built using Python, Pandas, and Streamlit.
</p>

---

## 📌 Project Overview

Money Dashboard is a personal finance data analysis and visualization project that helps users understand their financial activities, track savings, and analyze spending patterns.

It processes transaction data from a CSV file and presents useful financial insights through interactive metrics, charts, and tables.

The project uses a synthetic transaction dataset covering January to December 2026 to demonstrate financial analysis across different months.

## ✨ Features

- **Financial Overview:** Displays total income, total expenses, net savings, and average daily spending.
- **Date Range Filtering:** Filters financial data based on a selected date range.
- **Monthly Financial Summary:** Shows monthly income, expenses, and savings.
- **Income Analysis:** Visualizes monthly income trends and income distribution by source.
- **Spending by Category:** Visualizes expenses across different categories using a bar chart.
- **Category Filtering:** Allows users to analyze expenses for selected categories.
- **Top 5 Expenses:** Displays the five largest individual expenses with their dates, descriptions, categories, and amounts.
- **Data Cleaning:** Handles date formatting, category standardization, duplicate records, and data preparation.
- **Unit Testing:** Uses pytest to validate financial calculations, filtering functions, and edge cases.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data cleaning, manipulation, and analysis.
- **Streamlit** – Interactive dashboard development.
- **Pytest** – Unit testing and validation.
- **CSV** – Transaction data storage.

## 📂 Project Structure

```text
money-dashboard/
│
├── data/
│   └── transactions.csv
│
├── screenshots/
│   ├── dashboard-details.png
│   └── dashboard-overview.png
│
├── app.py
├── data_utils.py
├── metrics.py
├── test_metrics.py
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|---|---|
| `app.py` | Main Streamlit application and dashboard UI. |
| `data_utils.py` | Loads, cleans, and prepares transaction data. |
| `metrics.py` | Contains functions for financial calculations, filtering, and analysis. |
| `test_metrics.py` | Contains unit tests for validating financial calculations and data filtering. |
| `transactions.csv` | Stores transaction records. |
| `requirements.txt` | Lists project dependencies. |
| `.gitignore` | Specifies files and folders Git should ignore. |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/snishtha20/money-dashboard.git
```

### 2. Navigate to the Project Directory

```bash
cd money-dashboard
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

## 🧪 Running Tests

The project uses pytest to verify financial calculations, filtering functions, and edge cases.

Run the following command from the project directory:

```bash
pytest -v
```

<!-- ## 📸 Dashboard Preview

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### Expense Details

![Expense Details](screenshots/dashboard-details.png) -->

## 👩‍💻 Author

**Nishtha Singh**

B.Tech – Computer Science and Engineering

---

⭐ If you find this project useful, feel free to explore the repository!