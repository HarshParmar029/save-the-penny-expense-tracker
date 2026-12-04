<div align="center">

# 🐷 Save the Penny
### Personal Expense Tracker with a Virtual Pet, built in Python

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Charts-11557c)
![Flask](https://img.shields.io/badge/Flask-Web%20UI-000000?logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-2f9e44)

**Keep Piggy happy until the month ends!**

</div>

---

## 📌 Project Details

| | |
|---|---|
| **Project** | Mini Project 3: Save the Penny |
| **Course** | PWP (Programming with Python) |
| **Programme** | B.Tech ICT, Semester 3 |
| **Student** | Harsh Parmar |
| **Enrollment No.** | 92500133012 |
| **University** | Marwadi University, Rajkot |

## 🎯 Problem Statement

Pocket money is gone before the month ends and nobody knows where it went. This project is a Python expense tracker with a virtual pet, **Piggy**, whose mood changes with spending. The mission is to keep Piggy happy until the month ends.

## ✨ Features

- 💰 Set a monthly budget (must be more than zero)
- ➕ Add expenses with amount, category and note; **today's date is saved automatically**
- 📋 View all expenses in a clean table
- 📊 Summary: total spent, money left, percentage of budget used
- 🐷 Piggy's mood changes with spending
- 🏅 Badges for good habits
- 🥧 Pie chart of spending by category (Matplotlib)
- 💾 Expenses saved to a CSV file and loaded again on start (Pandas)
- 🛡️ Error handling for wrong amounts, wrong categories and a missing file
- 🌐 **Bonus:** a Flask web dashboard with CSV and chart download buttons

## 🐷 Piggy's Moods

| Budget used | Mood | Message |
|---|---|---|
| Below 50% | 😄 Happy | Great going! |
| 50% to below 80% | 🙂 Okay | Keep an eye on it. |
| 80% to 100% | 😟 Worried | Slow down! |
| Above 100% | 😵 Broke | Piggy is empty! |

## 🏅 Badges

| Badge | How to earn it |
|---|---|
| First Step | Add your first expense |
| Record Keeper | Add 10 expenses |
| Smart Saver | Have 10 or more expenses and use less than 80% of the budget |

**Categories:** Food, Travel, Study, Fun, Other

## 🧱 Project Structure

```
Save_the_Penny/
├── main.py              # Menu-driven program (while + if-elif-else)
├── expense_tracker.py   # ExpenseTracker class (the one class)
├── piggy_module.py      # User-defined module: categories tuple, validation, mood, badges
├── web_app.py           # Bonus: Flask web dashboard
├── expenses.csv         # Saved expenses (one file = one month)
├── requirements.txt     # Dependencies
├── screenshots/         # Menu, outputs and pie chart screenshots
└── README.md
```

## 🧠 How It Works

- **List of dictionaries:** every expense is `{"date", "amount", "category", "note"}`, stored in a list.
- **Tuple:** `CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")` cannot be changed by mistake.
- **One class:** `ExpenseTracker` handles adding, totals, mood, badges, CSV and the pie chart.
- **One user-defined module:** `piggy_module.py` holds validation and the mood and badge rules.
- **datetime:** `date.today()` stamps each expense automatically.
- **Pandas:** reads and writes the CSV and groups spending by category.
- **Matplotlib:** draws the pie chart and saves it as an image.

## 🚀 Installation and Run

```bash
git clone https://github.com/<your-username>/save-the-penny-expense-tracker.git
cd save-the-penny-expense-tracker
pip install -r requirements.txt
```

**Command-line version**
```bash
python main.py
```

**Web version** (then open http://127.0.0.1:5000)
```bash
python web_app.py
```

## 🖥️ Sample Run

```text
Enter monthly budget:
>> 3000
===== SAVE THE PIGGY =====
1. Add expense
2. Show expenses
3. Summary
4. Piggy's mood
5. My badges
6. Pie chart
0. Save and exit
Enter your choice:
>> 3
Total spent : 1910
Money left  : 1090
Budget used : 63.67%
Enter your choice:
>> 4
Piggy is Okay: Keep an eye on it.
Enter your choice:
>> 5
Badges: First Step, Record Keeper, Smart Saver
```

## 📸 Screenshots

### Command-line version
| Menu | Add expense |
|---|---|
| ![Menu](screenshots/01_menu.png) | ![Add expense](screenshots/02_add_expense.png) |

| Summary | Piggy's mood |
|---|---|
| ![Summary](screenshots/03_summary.png) | ![Mood](screenshots/04_mood.png) |

| Badges | Pie chart |
|---|---|
| ![Badges](screenshots/05_badges.png) | ![Pie chart](screenshots/06_pie_chart.png) |

### Error handling
![Errors](screenshots/07_error_handling.png)

### Web dashboard
![Web dashboard](screenshots/08_web_dashboard.png)

### Saved CSV
![CSV](screenshots/10_csv_saved.png)

## 🛡️ Error Handling

| Wrong input | What happens |
|---|---|
| Budget or amount is `0` or negative | "Must be more than zero", asks again |
| Budget or amount is text like `abc` | "Must be a number", asks again |
| Category is not in the list (like `Gym`) | Shows the valid categories, asks again |
| Category typed in any case (`food`) | Accepted and saved as `Food` |
| CSV file missing | "Starting fresh", no crash |
| CSV file empty or wrong columns | "Starting fresh", no crash |
| Invalid rows inside the CSV | Skipped, valid rows still load |
| Invalid menu choice | "Please enter 0 to 6" |
| Pie chart with no expenses | "No expenses yet" message |

## ✅ Test Cases

| # | Input | Expected result | Status |
|---|---|---|---|
| 1 | Budget `0`, `abc`, then `3000` | Two errors, then accepted | Pass |
| 2 | Amount `-5`, `abc`, `1800` | Two errors, then accepted | Pass |
| 3 | Category `Gym`, then `food` | Error, then saved as Food | Pass |
| 4 | 1800 spent on 3000 budget | Budget used 60%, Piggy Okay | Pass |
| 5 | Spent below 50% | Piggy Happy | Pass |
| 6 | Spent 80% to 100% | Piggy Worried | Pass |
| 7 | Spent above 100% | Piggy Broke | Pass |
| 8 | 10 expenses, under 80% used | Smart Saver badge earned | Pass |
| 9 | Run with no `expenses.csv` | "Starting fresh" message | Pass |
| 10 | Exit with `0` and rerun | Expenses reload from CSV | Pass |

## ☑️ Requirement Checklist

- [x] Menu using `while` and `if-elif-else`
- [x] List of dictionaries for expenses, tuple for categories
- [x] One class and one user-defined module
- [x] `datetime`, Pandas and Matplotlib
- [x] Error handling for amounts, categories and a missing file
- [x] CSV save and load, one file per month
- [x] Pie chart of spending by category
- [x] Source code, CSV file and screenshots in the repo

## 👨‍💻 Author

**Harsh Parmar**, B.Tech ICT (Sem 3), Marwadi University
Enrollment No.: 92500133012
Video Link:
https://drive.google.com/file/d/1_ssutosutF-vkm2IQrYpUFwpKWjO6MiO/view?usp=sharing

---
<div align="center">⭐ Built with Python. Save the penny, keep Piggy happy! 🐷</div>
