"""
expense_tracker.py - ExpenseTracker class (the one class of the project)
Course : PWP | Student: Harsh Parmar | Enrollment: 92500133012
"""
from datetime import date
import pandas as pd
import matplotlib.pyplot as plt
import piggy_module as pm


class ExpenseTracker:
    COLUMNS = ["date", "amount", "category", "note"]

    def __init__(self, budget, filename="expenses.csv"):
        if budget <= 0:
            raise ValueError("Budget must be more than zero.")
        self.budget = budget
        self.filename = filename
        self.expenses = []          # list of dictionaries

    # ---------- expenses ----------
    def add_expense(self, amount, category, note):
        expense = {
            "date": date.today().isoformat(),     # today's date, automatic
            "amount": pm.parse_amount(amount),
            "category": pm.normalize_category(category),
            "note": note.strip() or "-",
        }
        self.expenses.append(expense)
        return expense

    def total_spent(self):
        return sum(e["amount"] for e in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def percent_used(self):
        return self.total_spent() / self.budget * 100

    def mood(self):
        return pm.get_mood(self.percent_used())

    def badges(self):
        return pm.get_badges(len(self.expenses), self.percent_used())

    # ---------- CSV ----------
    def save_csv(self):
        pd.DataFrame(self.expenses, columns=self.COLUMNS).to_csv(self.filename, index=False)

    def load_csv(self):
        """Load expenses from CSV. Returns a message string."""
        try:
            df = pd.read_csv(self.filename)
        except FileNotFoundError:
            return f"No saved file '{self.filename}' found. Starting fresh."
        except pd.errors.EmptyDataError:
            return "Saved file is empty. Starting fresh."
        if not set(self.COLUMNS).issubset(df.columns):
            return "Saved file has wrong columns. Starting fresh."
        skipped = 0
        for row in df.to_dict("records"):
            try:
                self.expenses.append({
                    "date": str(row["date"]),
                    "amount": pm.parse_amount(row["amount"]),
                    "category": pm.normalize_category(row["category"]),
                    "note": str(row["note"]) if pd.notna(row["note"]) else "-",
                })
            except ValueError:
                skipped += 1
        msg = f"Loaded {len(self.expenses)} expense(s) from '{self.filename}'."
        return msg + (f" Skipped {skipped} invalid row(s)." if skipped else "")

    # ---------- chart ----------
    def build_pie(self):
        """Return a Matplotlib figure of spending by category, or None."""
        if not self.expenses:
            return None
        totals = pd.DataFrame(self.expenses).groupby("category")["amount"].sum()
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.pie(totals, labels=totals.index, autopct="%1.1f%%", startangle=90)
        ax.set_title("Spending by Category")
        return fig

    def pie_chart(self, image_file="piggy_pie_chart.png"):
        fig = self.build_pie()
        if fig is None:
            print("No expenses yet, nothing to draw.")
            return
        fig.savefig(image_file, dpi=150, bbox_inches="tight")
        print(f"Pie chart saved as {image_file}")
        plt.show()
        plt.close(fig)
