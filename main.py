"""
Mini Project 3: Save the Penny (Personal Expense Tracker)
Course : PWP | ICT Sem 3 | Student: Harsh Parmar | Enrollment: 92500133012
Run    : python main.py
"""
from expense_tracker import ExpenseTracker
import piggy_module as pm


def ask_budget():
    while True:
        try:
            return pm.parse_amount(input("Enter monthly budget:\n>> "))
        except ValueError as error:
            print("Error:", error)


def show_expenses(tracker):
    if not tracker.expenses:
        print("No expenses yet.")
        return
    print(f"{'No':<4}{'Date':<12}{'Amount':<10}{'Category':<10}Note")
    for i, e in enumerate(tracker.expenses, 1):
        print(f"{i:<4}{e['date']:<12}{pm.fmt(e['amount']):<10}{e['category']:<10}{e['note']}")


def add_expense(tracker):
    while True:
        try:
            amount = pm.parse_amount(input("Enter amount:\n>> "))
            break
        except ValueError as error:
            print("Error:", error)
    while True:
        try:
            category = pm.normalize_category(input("Enter category:\n>> "))
            break
        except ValueError as error:
            print("Error:", error)
    note = input("Enter note:\n>> ")
    tracker.add_expense(amount, category, note)
    print("Expense added.")


def main():
    budget = ask_budget()
    tracker = ExpenseTracker(budget)
    print(tracker.load_csv())

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense\n2. Show expenses\n3. Summary")
        print("4. Piggy's mood\n5. My badges\n6. Pie chart\n0. Save and exit")
        choice = input("Enter your choice:\n>> ").strip()

        if choice == "1":
            add_expense(tracker)
        elif choice == "2":
            show_expenses(tracker)
        elif choice == "3":
            print(f"Total spent : {pm.fmt(tracker.total_spent())}")
            print(f"Money left  : {pm.fmt(tracker.money_left())}")
            print(f"Budget used : {pm.fmt(round(tracker.percent_used(), 2))}%")
        elif choice == "4":
            mood, message = tracker.mood()
            print(f"Piggy is {mood}: {message}")
        elif choice == "5":
            badges = tracker.badges()
            print("Badges:", ", ".join(badges) if badges else "None yet. Add an expense!")
        elif choice == "6":
            tracker.pie_chart()
        elif choice == "0":
            tracker.save_csv()
            print(f"Saved to {tracker.filename}. Bye!")
            break
        else:
            print("Invalid choice. Please enter 0 to 6.")


if __name__ == "__main__":
    main()
