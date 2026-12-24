
from datetime import date

class Expense:
    def __init__(self, amount, category, note="", spent_date=None):
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer (MMK).")
        clean_category = str(category).strip().title()
        if not clean_category:
            raise ValueError("Category cannot be empty.")
        
        self.amount = amount
        self.category = clean_category
        self.note = str(note).strip() or "-"
        self.date = spent_date or date.today().isoformat()

    def format_row(self):
        return f"[{self.date}] {self.category:<10} | {self.amount:>9,} MMK | {self.note}"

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
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0) + exp.amount
        return summary


def read_amount(prompt="Amount (MMK): "):
    while True:
        raw = input(prompt).strip().replace(",", "")
        try:
            amount = int(raw)
            if amount <= 0:
                print("! Amount must be > 0 MMK.")
                continue
            return amount
        except ValueError:
            print("! Numbers only (e.g. 3500).")

def read_non_empty(prompt="Amount (MMK): "):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("! Input cannot be empty.")

def print_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("-" * 50)
    for exp in expenses:
        print(exp.format_row())
    print("-" * 50)


def run_cli():
    tracker = BudgetTracker()
    while True:
        print("\n1. Add | 2. View | 3. Filter | 4. Summary | 5. Exit")
        choice = input("Choose (1-5): ").strip()
        
        if choice == "1":
            amt = read_amount()
            cat = read_non_empty("Category: ")
            note = input("Note (optional): ").strip()
            exp = tracker.add_expense(amt, cat, note)
            print(f"+ Saved: {exp.format_row()}")
            
        elif choice == "2":
            print_expenses(tracker.list_expenses())
            
        elif choice == "3":
            cat = read_non_empty("Filter category: ")
            print_expenses(tracker.filter_by_category(cat))
            
        elif choice == "4":
            summary = tracker.category_summary()
            if not summary:
                print("No expenses yet.")
            else:
                print("\n--- Summary ---")
                for cat, total in summary.items():
                    print(f"{cat:<12}: {total:>9,} MMK")
                print("-" * 26)
                print(f"{'Total':<12}: {tracker.total_spent():>9,} MMK")
                
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("! Invalid choice. Enter 1 to 5.")


run_cli()


