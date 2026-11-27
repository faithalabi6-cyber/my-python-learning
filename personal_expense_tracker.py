class Expense:
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description
lunch = Expense(5000, "food", "lunch")
transport = Expense(2000, "Transport", "Bus fare")
class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    def add_expense(self, expense):
        self.expenses.append(expense)
tracker = ExpenseTracker()
tracker.add_expense(lunch)
tracker.add_expense(transport)
def view_expense(self):
    for expense in self.expenses:
        print(f"Amount: {expense.amount}, Category: {expense.category}, Description: {expense.description}")
        
