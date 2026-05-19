import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import os

FILE_NAME = "expenses.csv"

# Load existing data or create new
if os.path.exists(FILE_NAME):
    df = pd.read_csv(FILE_NAME)
else:
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])

# Save data
def save_data():
    df.to_csv(FILE_NAME, index=False)

# Add expense
def add_expense():
    global df
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()

    try:
        if date == "" or category == "" or amount == "":
            raise ValueError("All fields are required")

        amount = float(amount)

        new_data = pd.DataFrame([[date, category, amount]],
                                columns=["Date", "Category", "Amount"])
        df = pd.concat([df, new_data], ignore_index=True)

        save_data()
        show_expenses()

        messagebox.showinfo("Success", "Expense added!")

        date_entry.delete(0, tk.END)
        category_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

    except ValueError as e:
        messagebox.showerror("Error", str(e))

# Show expenses in table
def show_expenses():
    for row in tree.get_children():
        tree.delete(row)

    for index, row in df.iterrows():
        tree.insert("", tk.END, values=(row["Date"], row["Category"], row["Amount"]))

# Calculate total
def show_total():
    try:
        total = df["Amount"].sum()
        messagebox.showinfo("Total Expense", f"Total = ₹{total}")
    except:
        messagebox.showerror("Error", "Cannot calculate total")

# Delete selected expense
def delete_expense():
    global df
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a record to delete")
        return

    for item in selected:
        values = tree.item(item, "values")
        df = df[~((df["Date"] == values[0]) &
                (df["Category"] == values[1]) &
                (df["Amount"] == float(values[2])))]

    save_data()
    show_expenses()
    messagebox.showinfo("Deleted", "Expense removed")

# UI Setup
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("700x500")
root.configure(bg="#f5f5f5")

style = ttk.Style()
style.theme_use("clam")

# Labels & Entries
tk.Label(root, text="Date", bg="#f5f5f5").grid(row=0, column=0, padx=10, pady=10)
date_entry = ttk.Entry(root)
date_entry.grid(row=0, column=1)

tk.Label(root, text="Category", bg="#f5f5f5").grid(row=0, column=2)
category_entry = ttk.Entry(root)
category_entry.grid(row=0, column=3)

tk.Label(root, text="Amount", bg="#f5f5f5").grid(row=0, column=4)
amount_entry = ttk.Entry(root)
amount_entry.grid(row=0, column=5)

# Buttons
ttk.Button(root, text="Add Expense", command=add_expense).grid(row=1, column=1, pady=10)
ttk.Button(root, text="Show Expenses", command=show_expenses).grid(row=1, column=2)
ttk.Button(root, text="Total", command=show_total).grid(row=1, column=3)
ttk.Button(root, text="Delete", command=delete_expense).grid(row=1, column=4)

# Table
columns = ("Date", "Category", "Amount")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.grid(row=2, column=0, columnspan=6, padx=10, pady=20)

show_expenses()

root.mainloop()