import pandas as pd
import os

def clean_expense_data(input_path="data/expenses.csv", output_path="data/cleaned_expenses.csv"):
    df = pd.read_csv(input_path)

    df = df.drop_duplicates()
    df = df.dropna(subset=["Date", "Category", "Amount", "Type"])

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    df = df.dropna(subset=["Date", "Amount"])

    df["Category"] = df["Category"].astype(str).str.strip().str.title()
    df["Description"] = df["Description"].astype(str).str.strip().str.title()
    df["Payment_Method"] = df["Payment_Method"].astype(str).str.strip().str.title()
    df["Type"] = df["Type"].astype(str).str.strip().str.title()

    df["Month"] = df["Date"].dt.month_name()
    df["Month_Number"] = df["Date"].dt.month
    df["Weekday"] = df["Date"].dt.day_name()
    df["Day"] = df["Date"].dt.day

    os.makedirs("data", exist_ok=True)
    df.to_csv(output_path, index=False)

    print("Data cleaning completed successfully.")
    print(f"Cleaned file saved as {output_path}")
    print(df.head())

    return df

if __name__ == "__main__":
    clean_expense_data()