import pandas as pd
import os

def analyze_expenses(input_path="data/cleaned_expenses.csv"):
    df = pd.read_csv(input_path)

    expense_df = df[df["Type"] == "Expense"]
    income_df = df[df["Type"] == "Income"]

    total_income = income_df["Amount"].sum()
    total_expense = expense_df["Amount"].sum()
    balance = total_income - total_expense

    expense_ratio = (total_expense / total_income) * 100 if total_income else 0

    category_spending = (
        expense_df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    monthly_expense = (
        expense_df.groupby("Month_Number")["Amount"]
        .sum()
        .sort_index()
    )

    payment_summary = (
        expense_df.groupby("Payment_Method")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    top_category = category_spending.idxmax()
    top_category_amount = category_spending.max()
    average_monthly_expense = monthly_expense.mean()
    highest_month = monthly_expense.idxmax()
    lowest_month = monthly_expense.idxmin()

    os.makedirs("outputs", exist_ok=True)

    category_spending.to_csv("outputs/category_spending.csv")
    monthly_expense.to_csv("outputs/monthly_expense.csv")
    payment_summary.to_csv("outputs/payment_method_summary.csv")

    insights = f"""
EXPENSE INTELLIGENCE REPORT

Total Income: ₹{total_income:,.0f}
Total Expense: ₹{total_expense:,.0f}
Balance: ₹{balance:,.0f}
Expense Ratio: {expense_ratio:.2f}%

Top Spending Category: {top_category}
Top Category Amount: ₹{top_category_amount:,.0f}

Average Monthly Expense: ₹{average_monthly_expense:,.0f}
Highest Spending Month Number: {highest_month}
Lowest Spending Month Number: {lowest_month}

Key Insights:
1. {top_category} is the highest spending category.
2. Total expense is ₹{total_expense:,.0f} against income of ₹{total_income:,.0f}.
3. Current balance is ₹{balance:,.0f}.
4. Expense ratio is {expense_ratio:.2f}%.
5. Month {highest_month} had the highest spending.

Recommendations:
1. Set a monthly budget for {top_category}.
2. Track fixed expenses like rent separately.
3. Reduce non-essential spending if expense ratio is above 80%.
4. Monitor payment methods to avoid overspending through cards.
5. Review monthly trends before planning the next month’s budget.
"""

    with open("outputs/insights_report.txt", "w", encoding="utf-8") as file:
        file.write(insights)

    print(insights)

if __name__ == "__main__":
    analyze_expenses()