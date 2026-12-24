from datetime import date

class Expense:
    def __init__(self, amount, category, note="", spent_date = None):
        if isinstance(amount,bool) or not isinstance(amount,int) or amount <= 0:
            raise ValueError("Amount must be positive integer(MMK) .")

        clean_category = str(category).strip().title()
        if not clean_category:
            raise ValueError("Category cannot be empty.")

        self.amount = amount
        self.category = clean_category
        self.note = str(note).strip() or "-"
        self.date = spent_date or date.today().isoformat()

        def format_row(self):
            return f"[{self.date}] {self.category:<10}| {self.amount:>9}MMK | {self.note}"

class BudgetTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category, note="", spent_date=None):
        expense = Expense(amount, category, note, spent_date)
        self.expenses.append(expense)
        return expense

    def list_expenses(self):
        return list(self.expenses)

    def total_spent(self):
        return sum(exp.amount for exp in self.expenses)

    def filter_by_category(self, category):
        target = str(category).strip().lower()
        return [exp for exp in self.expenses if exp.category.lower() == target]

    def category_summary(self):
        summary ={}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0) +exp.amount
        return summary

tracker = BudgetTracker()
assert tracker.total_spent() == 0   # Empty state

tracker.add_expense(3500, "food", "Coffee")
tracker.add_expense(5000, "Transport", "Grab")
tracker.add_expense(4500, " FOOD ", "Lunch")

assert tracker.total_spent() == 13000
assert len(tracker.filter_by_category("food")) == 2
assert tracker.filter_by_category("Travel") == []
assert tracker.category_summary() == {
    "Food": 8000,
    "Transport": 5000,
}
print("Slice 2 ALL TESTS PASSED!")

def read_amount(prompt="Amount (MMK): "):
    while True:
        raw = input(prompt).strip().replace(",","")
        try:
            amount = int(raw)
            if amount <= 0:
                print("! Amount must be > 0 MMK.")
                continue
            return amount
        except ValueError:
            print(" ! Numbers only (e.g. 3500).")
        