import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_visualizations(input_path="data/cleaned_expenses.csv"):
    df = pd.read_csv(input_path)
    expense_df = df[df["Type"] == "Expense"]

    os.makedirs("images", exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Category-wise spending
    category_spending = expense_df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=category_spending.index, y=category_spending.values)
    plt.title("Category-wise Expense Analysis")
    plt.xlabel("Category")
    plt.ylabel("Total Spending ₹")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("images/category_spending.png")
    plt.close()

    # 2. Monthly trend
    monthly_expense = expense_df.groupby("Month_Number")["Amount"].sum()

    plt.figure(figsize=(10, 6))
    plt.plot(monthly_expense.index, monthly_expense.values, marker="o")
    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Expense Amount ₹")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("images/monthly_trend.png")
    plt.close()

    # 3. Payment method
    payment_summary = expense_df.groupby("Payment_Method")["Amount"].sum()

    plt.figure(figsize=(8, 6))
    payment_summary.plot(kind="bar")
    plt.title("Spending by Payment Method")
    plt.xlabel("Payment Method")
    plt.ylabel("Total Amount ₹")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("images/payment_method.png")
    plt.close()

    # 4. Pie chart
    plt.figure(figsize=(8, 8))
    category_spending.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Expense Distribution by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("images/expense_distribution.png")
    plt.close()

    print("Visualizations created successfully.")
    print("Charts saved inside images folder.")

if __name__ == "__main__":
    create_visualizations()