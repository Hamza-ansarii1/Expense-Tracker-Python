import csv
from datetime import datetime

filename = r"D:\Python Programming\expenses.csv"

# Add new expense
def add_expense(date, category, amount, description):
    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print("Expense added!")

# Calculate monthly total
def monthly_total(month, year):
    total = 0
    with open(filename, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            try:
                expense_date = datetime.strptime(row[0], "%Y-%m-%d")
                if expense_date.month == month and expense_date.year == year:
                    total += float(row[2])
            except:
                continue
    print(f"Total expenses for {month}/{year}: {total}")

# View all expenses
def view_expenses():
    with open(filename, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

# CLI menu
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly Total")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Date (YYYY-MM-DD): ")
        category = input("Category: ")
        amount = input("Amount: ")
        description = input("Description: ")
        add_expense(date, category, amount, description)
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        month = int(input("Month (1-12): "))
        year = int(input("Year (YYYY): "))
        monthly_total(month, year)
    elif choice == "4":
        break
    else:
        print("Invalid choice!")