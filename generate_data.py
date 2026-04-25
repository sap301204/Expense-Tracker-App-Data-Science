import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_expense_data(rows=650):
    np.random.seed(42)

    categories = {
        "Food": ["Pizza", "Groceries", "Cafe", "Restaurant", "Snacks"],
        "Travel": ["Uber", "Train", "Bus", "Fuel", "Metro"],
        "Rent": ["Monthly Rent"],
        "Shopping": ["Clothes", "Shoes", "Accessories", "Electronics"],
        "Bills": ["Electricity", "Internet", "Mobile Recharge", "Water Bill"],
        "Entertainment": ["Netflix", "Movie", "Concert", "Gaming"],
        "Health": ["Medicine", "Doctor Visit", "Gym", "Checkup"],
        "Education": ["Books", "Online Course", "Stationery", "Exam Fees"]
    }

    payment_methods = ["UPI", "Cash", "Credit Card", "Debit Card", "Net Banking"]

    category_amount_range = {
        "Food": (100, 2500),
        "Travel": (80, 3000),
        "Rent": (9000, 20000),
        "Shopping": (500, 7000),
        "Bills": (400, 5000),
        "Entertainment": (150, 3500),
        "Health": (200, 5000),
        "Education": (300, 6000)
    }

    start_date = datetime(2025, 1, 1)
    records = []

    for _ in range(rows):
        category = np.random.choice(list(categories.keys()))
        description = np.random.choice(categories[category])
        min_amt, max_amt = category_amount_range[category]
        amount = np.random.randint(min_amt, max_amt)
        date = start_date + timedelta(days=np.random.randint(0, 365))

        records.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Category": category,
            "Description": description,
            "Amount": amount,
            "Payment_Method": np.random.choice(payment_methods),
            "Type": "Expense"
        })

    # Monthly salary / income
    for month in range(1, 13):
        records.append({
            "Date": f"2025-{month:02d}-01",
            "Category": "Salary",
            "Description": "Monthly Salary",
            "Amount": 50000,
            "Payment_Method": "Bank Transfer",
            "Type": "Income"
        })

    df = pd.DataFrame(records)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/expenses.csv", index=False)

    print("Synthetic expense dataset created successfully.")
    print("Saved as data/expenses.csv")
    print(df.head())

if __name__ == "__main__":
    generate_expense_data()