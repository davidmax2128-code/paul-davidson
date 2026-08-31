import sqlite3
import matplotlib.pyplot as plt
import datetime
import os

# -----------------------------
# Database Setup
# -----------------------------
DB_NAME = "expenses.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            note TEXT
        )
    ''')
    conn.commit()
    conn.close()

# -----------------------------
# Add Expense
# -----------------------------
def add_expense(category, amount, note=""):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    date = datetime.date.today().strftime("%Y-%m-%d")
    cursor.execute("INSERT INTO expenses (category, amount, date, note) VALUES (?, ?, ?, ?)",
                   (category, amount, date, note))
    conn.commit()
    conn.close()
    print(f"✅ Added expense: {category} - ₹{amount} on {date}")

# -----------------------------
# View All Expenses
# -----------------------------
def view_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    print("\n📒 Expense Records:")
    for row in rows:
        print(f"ID:{row[0]} | {row[1]} | ₹{row[2]} | {row[3]} | Note: {row[4]}")

# -----------------------------
# Monthly Summary
# -----------------------------
def monthly_summary(year, month):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses WHERE strftime('%Y', date)=? AND strftime('%m', date)=? GROUP BY category",
                   (str(year), f"{month:02d}"))
    rows = cursor.fetchall()
    conn.close()
    print(f"\n📊 Monthly Summary for {year}-{month:02d}:")
    total = 0
    for row in rows:
        print(f"{row[0]}: ₹{row[1]}")
        total += row[1]
    print(f"Total: ₹{total}")
    return rows

# -----------------------------
# Plot Expenses by Category
# -----------------------------
def plot_expenses(year, month):
    data = monthly_summary(year, month)
    if not data:
        print("No data to plot.")
        return
    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]
    plt.figure(figsize=(8,6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    plt.title(f"Expense Distribution - {year}-{month:02d}")
    plt.show()

# -----------------------------
# Plot Expenses Over Time
# -----------------------------
def plot_expenses_over_time():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT date, SUM(amount) FROM expenses GROUP BY date ORDER BY date")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        print("No data to plot.")
        return
    dates = [row[0] for row in rows]
    amounts = [row[1] for row in rows]
    plt.figure(figsize=(10,6))
    plt.plot(dates, amounts, marker='o', linestyle='-', color='b')
    plt.xticks(rotation=45)
    plt.xlabel("Date")
    plt.ylabel("Total Expense (₹)")
    plt.title("Expenses Over Time")
    plt.tight_layout()
    plt.show()

# -----------------------------
# Delete Expense
# -----------------------------
def delete_expense(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()
    print(f"🗑️ Deleted expense ID {expense_id}")

# -----------------------------
# CLI Menu
# -----------------------------
def menu():
    init_db()
    while True:
        print("\n====== Personal Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Plot Expenses by Category")
        print("5. Plot Expenses Over Time")
        print("6. Delete Expense")
        print("7. Exit")
        choice = input("Enter choice: ")
        
        if choice == "1":
            category = input("Enter category (Food, Travel, etc.): ")
            amount = float(input("Enter amount: "))
            note = input("Enter note (optional): ")
            add_expense(category, amount, note)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (MM): "))
            monthly_summary(year, month)
        elif choice == "4":
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (MM): "))
            plot_expenses(year, month)
        elif choice == "5":
            plot_expenses_over_time()
        elif choice == "6":
            expense_id = int(input("Enter expense ID to delete: "))
            delete_expense(expense_id)
        elif choice == "7":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
