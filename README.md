# Expense Tracker CLI

A simple command-line expense tracker built in Python. Add, view, categorize, and delete expenses, with all data persisted locally in a JSON file.

## Features

- **Add Expense** — record an expense under a category (Food, Grocery, Shopping, Gas, Other), amount, and description
- **View All Expenses** — list every recorded expense with ID, category, description, amount, and timestamp
- **View by Category** — filter and display expenses belonging to a specific category
- **View Total** — see the sum of all recorded expenses
- **Delete Expense** — remove an expense by its ID
- **Input validation** — rejects non-numeric input, negative amounts, and invalid menu choices, with reprompting instead of crashing
- **Corruption handling** — if `Expenses.json` is ever empty or malformed, the app backs it up automatically and starts fresh instead of crashing

## Requirements

- Python 3.x
- **Windows only** — this project uses the built-in `msvcrt` module (for "press any key to continue" prompts) and `cls` for clearing the screen, both of which are Windows-specific

## Installation

```bash
git clone https://github.com/<your-username>/expense-tracker-cli.git
cd expense-tracker-cli
python expense_tracker.py
```

No external dependencies — everything used (`json`, `datetime`, `os`, `msvcrt`, `shutil`) is part of Python's standard library.

## Usage

Run the script and use the on-screen menu:

```
---------------------------------------
                Main Menu
---------------------------------------
1. Add Expense
2. View All Expenses
3. View by Category
4. View Total
5. Delete Expense
6. Exit
Enter:
```

- Selecting **1** walks you through picking a category, entering an amount, and adding a description.
- Selecting **2** lists every stored expense.
- Selecting **3** lets you pick a category and shows only matching expenses.
- Selecting **4** shows the total amount spent across all expenses.
- Selecting **5** asks for an expense ID and deletes it if found.
- Selecting **6** exits the program.

## Data Storage

All expenses are stored in `Expenses.json` in the same directory as the script, in the following format:

```json
[
  {
    "id": 1,
    "category": "Food",
    "amount": 25.0,
    "description": "lunch",
    "time": "2026-07-05 19:54:55.644850"
  }
]
```

If this file becomes corrupted or unreadable, the app automatically backs it up as `Expenses.json.bak`, warns you, and starts with a clean file rather than crashing.

## Project Status

This is a learning project built while working through backend/Python fundamentals. Planned improvements:

- [ ] Cross-platform support (replace `msvcrt`/`cls` with platform-independent alternatives)
- [ ] Empty description validation
- [ ] Edit existing expenses (not just delete/re-add)
- [ ] Date-range filtering
- [ ] Migrate storage from JSON to a proper database (SQLite/PostgreSQL)

## License

MIT
