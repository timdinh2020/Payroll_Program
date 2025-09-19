import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Payroll Table")
root.geometry("800x300")

columns = ("Name", "Option", "Rate", "Commission", "Income", "Days")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.pack(fill="both", expand=True)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=100)

# Sample data
data = [
    ("Susan", "Daily", "$180", "-", "$3600", "12"),
    ("Mary", "Commission", "-", "6/10", "$3400", "11"),
    ("John", "Commission", "-", "5/10", "$3000", "10"),
    ("Tiger", "Commission", "-", "6/10", "$2000", "11"),
    ("Jayda", "Daily", "$150", "-", "$900", "4"),
    ("Lucy", "Daily", "$180", "-", "$1200", "10"),
]

for row in data:
    tree.insert("", tk.END, values=row)

root.mainloop()