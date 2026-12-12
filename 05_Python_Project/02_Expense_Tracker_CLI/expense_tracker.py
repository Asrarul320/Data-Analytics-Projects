import csv
import os
from datetime import datetime


class Expense:
    def __init__(self, amount, category, note, date=None):
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")
        self.amount = float(amount)
        self.category = category.strip().title()
        self.note = note.strip()

    def to_list(self):
        return [self.date, self.amount, self.category, self.note]


class ExpenseTracker:
    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.headers = ["Date", "Amount", "Category", "Note"]
        self.initialize_file()

    def initialize_file(self):
        # Create CSV file with headers if it does not exist
        if not os.path.exists(self.filename):
            with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(self.headers)

    def add_expense(self, expense):
        with open(self.filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(expense.to_list())
        print("Expense added successfully.")

    def read_expenses(self):
        expenses = []
        try:
            with open(self.filename, mode="r", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip header row
                for row in reader:
                    if row:
                        expenses.append(row)
        except FileNotFoundError:
            self.initialize_file()
        return expenses

    def view_expenses(self):
        expenses = self.read_expenses()
        if not expenses:
            print("\nNo expenses found.")
            return

        print("\n--- All Expenses ---")
        print(f"{'No.':<5} {'Date':<12} {'Amount':<10} {'Category':<15} {'Note'}")
        print("-" * 55)
        for idx, row in enumerate(expenses, start=1):
            print(f"{idx:<5} {row[0]:<12} {float(row[1]):<10.2f} {row[2]:<15} {row[3]}")

    def delete_expense(self):
        expenses = self.read_expenses()
        if not expenses:
            print("\nNo expenses to delete.")
            return

        self.view_expenses()
        try:
            choice = int(input("\nEnter the expense number to delete: "))
            if 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)
                with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
                    writer = csv.writer(file)
                    writer.writerow(self.headers)
                    writer.writerows(expenses)
                print(f"Deleted: {removed[2]} - {removed[1]}")
            else:
                print("Invalid number selected.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    def summarize_expenses(self):
        expenses = self.read_expenses()
        if not expenses:
            print("\nNo expenses to summarize.")
            return

        total = 0.0
        category_totals = {}

        for row in expenses:
            amount = float(row[1])
            category = row[2]
            total += amount
            category_totals[category] = category_totals.get(category, 0.0) + amount

        print("\n--- Expense Summary ---")
        print(f"Total Spending: {total:.2f}")
        print("\nBy Category:")
        for cat, amt in category_totals.items():
            print(f"  {cat:<15}: {amt:.2f}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Summarize Expenses")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
                category = input("Enter category (Food, Travel, Bills, etc.): ")
                if not category.strip():
                    category = "General"
                note = input("Enter a short note: ")
                expense = Expense(amount, category, note)
                tracker.add_expense(expense)
            except ValueError:
                print("Invalid amount. Please enter numbers only.")

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.delete_expense()

        elif choice == "4":
            tracker.summarize_expenses()

        elif choice == "5":
            print("Exiting Expense Tracker. Goodbye!")
            break

        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
