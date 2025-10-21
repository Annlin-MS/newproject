# monthly_report.py
def calculate_summary(income_list, expense_list):
    total_income = sum(income_list)
    total_expenses = sum(expense_list)
    savings = total_income - total_expenses
    return total_income, total_expenses, savings

def display_summary(month, income_list, expense_list):
    total_income, total_expenses, savings = calculate_summary(income_list, expense_list)
    print(f"--- Monthly Report for {month} ---")
    print(f"Total Income: ₹{total_income}")
    print(f"Total Expenses: ₹{total_expenses}")
    print(f"Savings: ₹{savings}")
