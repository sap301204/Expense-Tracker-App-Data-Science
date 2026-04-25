from src.generate_data import generate_expense_data
from src.preprocess import clean_expense_data
from src.analysis import analyze_expenses
from src.visualization import create_visualizations

def main():
    print("Starting Expense Tracker App Project...")

    generate_expense_data()
    clean_expense_data()
    analyze_expenses()
    create_visualizations()

    print("Project completed successfully.")

if __name__ == "__main__":
    main()