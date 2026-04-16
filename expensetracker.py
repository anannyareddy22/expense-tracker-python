import json

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    
    def add_expense(self, amount, category, description):
        if amount <= 0:
            raise ValueError("Amount should be positive!")
        if not category:
            raise ValueError("Category is required!")
        
        expense = {
            "amount": amount,
            "category": category,
            "description": description
        }
        self.expenses.append(expense)
    
    def get_expenses(self):
        return self.expenses
    
    def get_summary(self):
        summary = {}
        for expense in self.expenses:
            category = expense["category"]
            amount = expense["amount"]

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount
        
        return summary
    
    def save_to_file(self, filename):
        with open(filename, "w") as f:
            json.dump(self.expenses, f, indent=4)
    
    def load_from_file(self, filename):
        try:
            with open(filename, "r") as f:
                self.expenses = json.load(f)
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            self.expenses = []



tracker = ExpenseTracker()
tracker.add_expense(50, "food", "lunch with friends")
tracker.add_expense(30, "transport", "uber to campus")
tracker.add_expense(100, "food", "weekly groceries")
tracker.add_expense(15, "fun", "netflix")

print("All expenses:")
for exp in tracker.get_expenses():
    print(f"  {exp['category']}: ${exp['amount']} - {exp['description']}")

print("\nSummary by category:")
for category, total in tracker.get_summary().items():
    print(f"  {category}: ${total}")

# save it
tracker.save_to_file("expenses.json")

# load it into a NEW tracker to prove it works
tracker2 = ExpenseTracker()
tracker2.load_from_file("expenses.json")
print(f"\nLoaded {len(tracker2.get_expenses())} expenses from file")