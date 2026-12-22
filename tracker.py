from datetime import date

expenses = []


def add_expense(amount, category, note=""):
    if amount <= 0:
        raise ValueError("Expense amount must be greater than zero.")
    expense = {
        "amount": amount,
        "category": category,
        "note": note,
        "date": str(date.today()),
    }
    expenses.append(expense)
    print(f"Added: {amount} on {category}")


def list_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']} | {e['category']:<10} | {e['amount']:>8.2f} | {e['note']}")


def total_spent():
    return sum(e["amount"] for e in expenses)


add_expense(1500, "food", "Lunch")
add_expense(450, "transport", "Bus pass")
list_expenses()
print(f"Total: {total_spent():.2f}")