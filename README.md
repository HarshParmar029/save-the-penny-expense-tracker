# Mini Project 3: Save the Penny (Personal Expense Tracker)

**Course:** PWP (Programming with Python) | **Programme:** B.Tech ICT, Semester 3
**Student:** Harsh Parmar | **Enrollment No.:** 92500133012 | **University:** Marwadi University

A Python expense tracker with a virtual pet, **Piggy**, whose mood changes with spending.

## Features
Budget input, add/show expenses (date saved automatically), summary, Piggy's mood, badges,
pie chart by category, CSV save/load, full error handling, plus a bonus web version (Flask).

## Files
| File | Purpose |
|---|---|
| main.py | Menu program (while + if-elif-else) |
| expense_tracker.py | `ExpenseTracker` class (the one class) |
| piggy_module.py | User-defined module: categories tuple, validation, mood, badges |
| web_app.py | Bonus web version, same class, module and CSV |
| expenses.csv | Saved expenses (one file = one month) |
| screenshots/ | Menu output text and pie chart |

## Run
    pip install -r requirements.txt
    python main.py          # command-line version
    python web_app.py       # web version, open http://127.0.0.1:5000

## Rules implemented
Mood: below 50% Happy, 50% to below 80% Okay, 80% to 100% Worried, above 100% Broke.
Badges: First Step (1 expense), Record Keeper (10 expenses), Smart Saver (10+ expenses and under 80% used).
Categories: Food, Travel, Study, Fun, Other.

## Error handling
Non-numeric, zero or negative budget/amount, invalid category, missing/empty/corrupt CSV, invalid menu choice.
