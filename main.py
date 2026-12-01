
expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food, Travel, Shopping, etc): ").strip().title()
    description = input("Enter short description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("\nAmount must be greater than zero.")
            return

    except ValueError:
        print("\nInvalid amount! Please enter a number.")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    print("\nExpense added successfully!")


def view_expenses():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")

    for i, e in enumerate(expenses, start=1):
        print(
            f"{i}. {e['date']} | {e['category']} | "
            f"{e['description']} | {e['amount']:.2f}"
        )


def view_total():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    total = 0

    for e in expenses:
        total += e["amount"]

    print(f"\nTotal Spending = {total:.2f}")


def view_category_spending():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    summary = {}

    for e in expenses:
        category = e["category"]

        if category in summary:
            summary[category] += e["amount"]
        else:
            summary[category] = e["amount"]

    print("\n--- Spending by Category ---")

    for category, amount in summary.items():
        print(f"{category}: {amount:.2f}")


print("Welcome to Expense Tracker!")

while True:
    print("\n==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. View Spending by Category")
    print("5. Exit")

    choice = input("Enter Your Choice (1-5): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        view_total()

    elif choice == "4":
        view_category_spending()

    elif choice == "5":
        print("\nThanks for using Expense Tracker! Take care!")
        break

    else:
        print("\nInvalid choice. Please try again.")
