# monthly_report.py
# Feature: Monthly Report Calculation
# Author: Annlin
# Reviewer: Ensure proper input validation and summary display

def calculate_summary(income_list, expense_list):
    """
    Calculates total income, total expenses, and savings.
    Validates that input lists are not empty.
    """
    if not income_list:
        raise ValueError("Income list cannot be empty")
    if not expense_list:
        raise ValueError("Expense list cannot be empty")
    
    total_income = sum(income_list)
    total_expenses = sum(expense_list)
    savings = total_income - total_expenses
    return total_income, total_expenses, savings

def display_summary(month, income_list, expense_list):
    """
    Displays a formatted monthly summary for income, expenses, and savings.
    """
    try:
        total_income, total_expenses, savings = calculate_summary(income_list, expense_list)
        print(f"\n--- Monthly Report for {month} ---")
        print(f"Total Income: ₹{total_income}")
        print(f"Total Expenses: ₹{total_expenses}")
        print(f"Savings: ₹{savings}")
    except ValueError as e:
        print(f"Error generating report: {e}")

# Example usage / test
if __name__ == "__main__":
    # Reviewer: Use realistic monthly data for testing
    income = [50000, 20000, 15000]      # Example income sources
    expenses = [20000, 10000, 5000]     # Example expenses
    display_summary("October 2025", income, expenses)
