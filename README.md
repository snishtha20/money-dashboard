# 💰 Money Dashboard

A personal finance dashboard built using Python, Pandas, and Streamlit to analyze income and expenses, track savings, and understand monthly spending patterns.

## 📌 Project Overview

Money Dashboard is a data analysis and visualization project that helps users understand their financial activities through an interactive dashboard.

It processes transaction data from a CSV file and presents useful financial insights through key metrics, charts, and tables.

## ✨ Features

- **Financial Overview:** Displays total income, total expenses, net savings, and average daily spending.
- **Spending by Category:** Visualizes expenses across different categories using a bar chart.
- **Monthly Financial Summary:** Shows monthly income, expenses, and savings.
- **Income vs Expenses:** Compares monthly income and expenses using a grouped bar chart.
- **Top 5 Expenses:** Displays the five largest individual expenses with their dates, descriptions, categories, and amounts.
- **Data Cleaning:** Handles date formatting, category standardization, duplicate records, and data preparation.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Pandas** – Data cleaning, manipulation, and analysis.
- **Streamlit** – Interactive dashboard development.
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
├── analysis.py
├── data_utils.py
├── metrics.py
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|---|---|
| `app.py` | Main Streamlit application and dashboard UI. |
| `analysis.py` | Data analysis and inspection. |
| `data_utils.py` | Loads and cleans transaction data. |
| `metrics.py` | Contains functions for financial calculations and analysis. |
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

## 📸 Dashboard Preview

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### Expense Details

![Expense Details](screenshots/dashboard-details.png)

## 👩‍💻 Author

**Nishtha Singh**

B.Tech – Computer Science and Engineering

---

⭐ If you find this project useful, feel free to explore the repository!