"""
piggy_module.py - user-defined module for Mini Project 3: Save the Penny
Course : PWP (Programming with Python) | ICT Sem 3
Student: Harsh Parmar | Enrollment: 92500133012
Holds categories, input validation, Piggy's mood and badge rules.
"""
import math

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")   # tuple of categories


def parse_amount(text):
    """Convert text to a positive number. Raises ValueError for bad input."""
    try:
        value = float(str(text).strip())
    except ValueError:
        raise ValueError("Amount must be a number (example: 250).")
    if not math.isfinite(value):
        raise ValueError("Amount must be a real number.")
    if value <= 0:
        raise ValueError("Amount must be more than zero.")
    return value


def normalize_category(text):
    """Match the category ignoring case. Raises ValueError if it is not valid."""
    cleaned = str(text).strip().lower()
    for category in CATEGORIES:
        if category.lower() == cleaned:
            return category
    raise ValueError("Category must be one of: " + ", ".join(CATEGORIES) + ".")


def get_mood(percent):
    """Return (mood, message) from the percentage of budget used."""
    if percent < 50:
        return "Happy", "Great going!"
    elif percent < 80:
        return "Okay", "Keep an eye on it."
    elif percent <= 100:
        return "Worried", "Slow down!"
    else:
        return "Broke", "Piggy is empty!"


def get_badges(expense_count, percent):
    """Return the list of badges earned."""
    badges = []
    if expense_count >= 1:
        badges.append("First Step")
    if expense_count >= 10:
        badges.append("Record Keeper")
    if expense_count >= 10 and percent < 80:
        badges.append("Smart Saver")
    return badges


def fmt(number):
    """Show 1800.0 as 1800 and 12.5 as 12.50."""
    return str(int(number)) if float(number).is_integer() else f"{number:.2f}"
