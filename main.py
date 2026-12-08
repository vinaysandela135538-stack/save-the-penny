"""Mini Project 3: Save the Penny (Personal Expense Tracker with Piggy)."""
from datetime import date

import matplotlib.pyplot as plt
import pandas as pd

from piggy_utils import (CATEGORIES, CSV_FILE, fmt, mood_for, piggy_face,
                         read_category, read_positive_amount)


class Piggy:
    """Holds the budget and expenses and works out Piggy's mood and badges."""

    def __init__(self, budget, expenses=None):
        self.budget = budget
        self.expenses = expenses if expenses is not None else []  # list of dicts

    def add_expense(self, amount, category, note):
        self.expenses.append({
            "date": date.today().isoformat(),
            "amount": amount,
            "category": category,
            "note": note,
        })

    def total_spent(self):
        return sum(e["amount"] for e in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def percent_used(self):
        return self.total_spent() / self.budget * 100

    def mood(self):
        return mood_for(self.percent_used())

    def badges(self):
        earned = []
        count = len(self.expenses)
        if count >= 1:
            earned.append("First Step")
        if count >= 10:
            earned.append("Record Keeper")
        if count >= 10 and self.percent_used() < 80:
            earned.append("Smart Saver")
        return earned


def load_data():
    """Load expenses (and the saved budget) from the CSV. Returns (expenses, budget)."""
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("No saved file found. Starting a fresh month.")
        return [], None
    except pd.errors.EmptyDataError:
        print("Saved file is empty. Starting a fresh month.")
        return [], None
    except Exception as err:
        print(f"Could not read {CSV_FILE} ({err}). Starting fresh.")
        return [], None

    needed = {"date", "amount", "category", "note"}
    if not needed.issubset(df.columns):
        print("Saved file has the wrong columns. Starting fresh.")
        return [], None

    df["note"] = df["note"].fillna("")
    expenses = df[["date", "amount", "category", "note"]].to_dict("records")
    budget = None
    if "budget" in df.columns and len(df) > 0:
        try:
            budget = float(df["budget"].iloc[0])
        except (TypeError, ValueError):
            budget = None
    print(f"Loaded {len(expenses)} saved expense(s).")
    return expenses, budget


def save_data(pig):
    """Save all expenses (with the budget in each row) to the CSV."""
    df = pd.DataFrame(pig.expenses,
                      columns=["date", "amount", "category", "note"])
    df["budget"] = pig.budget
    try:
        df.to_csv(CSV_FILE, index=False)
        print(f"Saved {len(df)} expense(s) to {CSV_FILE}.")
    except OSError as err:
        print(f"Could not save the file: {err}")


def ask_budget(saved_budget):
    if saved_budget is not None and saved_budget > 0:
        text = input(f"Enter monthly budget (press Enter to keep {fmt(saved_budget)}): ").strip()
        if text == "":
            return saved_budget
        try:
            value = float(text)
            if value > 0:
                return value
            print("Budget must be greater than zero.")
        except ValueError:
            print("Invalid budget.")
        return read_positive_amount("Enter monthly budget:\n>> ")
    return read_positive_amount("Enter monthly budget:\n>> ")


def show_expenses(pig):
    if not pig.expenses:
        print("No expenses yet.")
        return
    df = pd.DataFrame(pig.expenses)
    df.index = df.index + 1
    print(df.to_string())


def show_summary(pig):
    print(f"Total spent : {fmt(pig.total_spent())}")
    print(f"Money left  : {fmt(pig.money_left())}")
    print(f"Budget used : {fmt(pig.percent_used())}%")


def show_mood(pig):
    mood, message = pig.mood()
    print(piggy_face(mood))
    print(f"Piggy is {mood}: {message}")


def show_badges(pig):
    earned = pig.badges()
    print("Badges: " + (", ".join(earned) if earned else "None yet"))


def show_pie_chart(pig):
    if not pig.expenses:
        print("No expenses to chart yet.")
        return
    df = pd.DataFrame(pig.expenses)
    by_category = df.groupby("category")["amount"].sum()
    plt.figure(figsize=(6, 6))
    plt.pie(by_category, labels=by_category.index, autopct="%1.1f%%", startangle=90)
    plt.title("Spending by Category")
    plt.savefig("pie_chart.png")
    print("Chart saved as pie_chart.png")
    plt.show()


def add_expense_flow(pig):
    amount = read_positive_amount("Enter amount:\n>> ")
    print("Categories: " + ", ".join(CATEGORIES))
    category = read_category("Enter category:\n>> ")
    note = input("Enter note:\n>> ").strip()
    pig.add_expense(amount, category, note)
    print("Expense added.")


def print_menu():
    print("\n===== SAVE THE PIGGY =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Summary")
    print("4. Piggy's mood")
    print("5. My badges")
    print("6. Pie chart")
    print("0. Save and exit")


def main():
    expenses, saved_budget = load_data()
    pig = Piggy(ask_budget(saved_budget), expenses)

    while True:
        print_menu()
        choice = input("Enter your choice:\n>> ").strip()
        if choice == "1":
            add_expense_flow(pig)
        elif choice == "2":
            show_expenses(pig)
        elif choice == "3":
            show_summary(pig)
        elif choice == "4":
            show_mood(pig)
        elif choice == "5":
            show_badges(pig)
        elif choice == "6":
            show_pie_chart(pig)
        elif choice == "0":
            save_data(pig)
            print("Bye! Keep Piggy happy.")
            break
        else:
            print("Invalid choice. Please enter 0-6.")


if __name__ == "__main__":
    main()
