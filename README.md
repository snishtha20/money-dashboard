<h1 align="center">💰 Money Dashboard</h1>

<p align="center">
  An interactive personal finance dashboard built using Python, Pandas, and Streamlit.
</p>

<br>

<h3>📌 Project Overview</h3>

Money Dashboard is a personal finance data analysis and visualization project that helps users understand their financial activities, track savings, and analyze spending patterns.

It processes transaction data from a CSV file and presents useful financial insights through interactive metrics, charts, and tables.

The project uses a synthetic transaction dataset covering January to December 2026 to demonstrate financial analysis across different months.



<h3>✨ Features</h3>

- **Financial Overview:** Displays total income, total expenses, net savings, and average daily spending.
- **Date Range Filtering:** Filters financial data based on a selected date range.
- **Monthly Financial Summary:** Shows monthly income, expenses, and savings.
- **Income Analysis:** Visualizes monthly income trends and income distribution by source.
- **Spending by Category:** Visualizes expenses across different categories using a bar chart.
- **Category Filtering:** Allows users to analyze expenses for selected categories.
- **Top 5 Expenses:** Displays the five largest individual expenses with their dates, descriptions, categories, and amounts.
- **Add Transactions:** Allows users to add new income or expense records with input validation. Transactions are saved to the CSV file.
- **Data Cleaning:** Handles date formatting, category standardization, duplicate records, and data preparation.
- **Unit Testing:** Uses pytest to validate financial calculations, data handling, filtering functions, and edge cases.



<h3>🛠️ Technologies Used</h3>

- **Python** – Core programming language.
- **Pandas** – Data cleaning, manipulation, and analysis.
- **Streamlit** – Interactive dashboard development.
- **Pytest** – Unit testing and validation.
- **CSV** – Transaction data storage.


<h3>📸 Dashboard Screenshots</h3>

**Financial Overview**

![Dashboard Overview](screenshots/dashboard-overview.png)

**Dashboard Details**

![Dashboard Details](screenshots/dashboard-details.png)


<h3>📂 Project Structure</h3>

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

**File Description**

| File | Description |
|---|---|
| `app.py` | Main Streamlit application and dashboard UI. |
| `data_utils.py` | Loads, cleans, validates, and saves transaction data. |
| `metrics.py` | Contains functions for financial calculations, filtering, and analysis. |
| `test_metrics.py` | Contains unit tests for validating application logic and data handling. |
| `data/transactions.csv` | Stores transaction records. |
| `requirements.txt` | Lists project dependencies. |
| `.gitignore` | Specifies files and folders Git should ignore. |



<h3>⚙️ Installation and Setup</h3>

**1. Clone the Repository**

```bash
git clone https://github.com/snishtha20/money-dashboard.git
```

**2. Navigate to the Project Directory**

```bash
cd money-dashboard
```

**3. Install Dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Application**

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

**Note:** Run the commands from the project's root directory.



<h3>🧪 Running Tests</h3>

The project uses pytest to verify financial calculations, data handling, filtering functions, and edge cases.

Run the following command from the project directory:

```bash
pytest -v
```



<h3>💻 Python Version</h3>

Developed and tested using **Python 3.14.2**.



<h3>👩‍💻 Author</h3>

**Nishtha Singh**

B.Tech – Computer Science and Engineering