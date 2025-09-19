######################################
# Name: Payroll Program
# Author: Thinh Dinh
# Date: 8/18/2025
# Description: This program manages employee payroll information.
######################################
from employee import Employee
import json
from bson import ObjectId
import pymongo
from pymongo import MongoClient
from datetime import datetime
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Connect to MongoDB
client = MongoClient("mongodb+srv://root:myDatabase000@cluster-1.yc4ecuy.mongodb.net/")
db = client['payroll_db']
collection = db['employees']

# Load employees
emp_list_db = list(collection.find())

# Function to load employees from a JSON file/ dictionary
def load_emp_list(emp_list_db):
  emp_list = []
  for emp_dict in emp_list_db:
    # Remove MongoDB's _id field if present
    emp_dict.pop('_id', None)
    emp = Employee(**emp_dict)
    emp_list.append(emp)
  return emp_list

emp_list = load_emp_list(emp_list_db)



# Payroll program function
def Payroll_program():

  print("Welcome to Payroll Program")

  total_pay = 0
  timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
  #print(timestamp_str)
  report = "\n--------------------"
  report += "\nPayroll Report\n"+ timestamp_str + "\n"
  report += "===================="

  # Calculate and display pay for each employee
  for emp in emp_list:
    emp.display_info()
    
    if emp.option == 1:  # Daily rate
      pay = emp.rate * emp.worked_days
    elif emp.option == 2:  # Commission
      # Split the commission string into two parts
      split_comm = emp.comm.split('/')
      if len(split_comm) == 2:
        comm_rate = float(split_comm[0]) / float(split_comm[1])
        #print(comm_rate)
        pay = emp.income * comm_rate
      else:
        raise ValueError("Invalid commission format. Use 'X/Y' format.")
    else:
      print(f"Invalid option for {emp.name}.")
      continue

    # Update totals
    total_pay += pay
    print(f"Pay for {emp.name}: ${pay:.2f}\n")

    report += str(emp.return_info()) + "\nPay for {emp.name}: ${pay:.2f}\n".format(emp=emp, pay=pay)

  
  print(f"Total payroll for all employees: ${total_pay:.2f}\n")
  report += "====================\n"
  report += f"Total payroll for all employees: ${total_pay:.2f}\n"
  report += "--------------------\n"

  #print(report)
  # Write report to a text file
  try:
    with open("payroll_report.txt", "r", encoding="utf-8") as f:
      old_content = f.read()
  except FileNotFoundError:
    old_content = ""
  with open("payroll_report.txt", "w", encoding="utf-8") as f:
    f.write(report + "\n" + old_content)

  return


### Call the Payroll program function

root = tk.Tk()
root.title('Payroll Program')
root.geometry('700x700+50+50')

try:
  # Use iconphoto on Linux and macOS
  photo = tk.PhotoImage(file='./payroll_icon.png') #.png or .gif
  root.iconphoto(False, photo)
except tk.TclError:
  print("icon file not found.")

# place a label on the root window
program_title = tk.Label(root, text="PAYROLL PROGRAM")
program_title.pack()

menu_message = tk.Label(root, text="Menu:")
menu_message.pack()

# Create a frame to hold the buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

#messagebox.showinfo("Success", "Employee added!")
#messagebox.showerror("Input Error", "Please enter valid numeric values.")

# Create a container frame to hold different screens
container = tk.Frame(root)
container.pack(fill="both", expand=True)

employee_screen = tk.Frame(container)
payroll_screen = tk.Frame(container)

for screen in (employee_screen, payroll_screen):
  screen.grid(row=0, column=0, sticky="nsew")

def show_screen(screen):
    screen.tkraise()

# Create a Treeview widget for displaying employee data
columns = ("Name", "Option", "Rate", "Commission", "Income", "Days")
tree = ttk.Treeview(employee_screen, columns=columns, show="headings")
tree.pack(fill="both", expand=True)
# Set up column headings and widths
for col in columns:
  tree.heading(col, text=col)
  tree.column(col, anchor="center", width=100)


# Create a Text widget for displaying payroll output
payroll_output = tk.Text(payroll_screen, wrap="none", font=("Courier", 10))
payroll_output.pack(fill="both", expand=True)

#############################################################################
# Function to handle each menu option
def view_employees_gui():
  # Clear previous output
  for item in tree.get_children():
    tree.delete(item)
  emp_list = load_emp_list(emp_list_db)
  for emp in emp_list:
    #print(emp.return_info())
    #output_display.insert(tk.END, emp.return_info() + "\n")

    row = (emp.name, "Daily" if emp.option == 1 else "Commission", f"${emp.rate}" if emp.option == 1 else "-", emp.comm if emp.option == 2 else "-", f"${emp.income}", str(emp.worked_days))
    tree.insert("", tk.END, values=row)

  show_screen(employee_screen)


def calculate_payroll_gui():
  #output_display.delete("1.0", tk.END)
  payroll_output.delete("1.0", tk.END)
  total_pay = 0
  for emp in emp_list:
      if emp.option == 1:
          pay = emp.rate * emp.worked_days
      elif emp.option == 2:
          split_comm = emp.comm.split('/')
          pay = emp.income * (float(split_comm[0]) / float(split_comm[1])) if len(split_comm) == 2 else 0
      else:
          pay = 0
      total_pay += pay
      payroll_output.insert(tk.END, f"{emp.name:<10} ${pay:.2f}\n")
  payroll_output.insert(tk.END, f"\nTotal Payroll: ${total_pay:.2f}")

  show_screen(payroll_screen)


def add_employee_gui():
  form = tk.Toplevel(root)
  form.title("Add New Employee")
  form.geometry("400x400")

  # Labels and Entry fields
  tk.Label(form, text="Name").grid(row=0, column=0, sticky="w", padx=10, pady=5)
  name_entry = tk.Entry(form)
  name_entry.grid(row=0, column=1, padx=10)

  tk.Label(form, text="Daily Rate").grid(row=1, column=0, sticky="w", padx=10, pady=5)
  rate_entry = tk.Entry(form)
  rate_entry.grid(row=1, column=1, padx=10)

  tk.Label(form, text="Option (1=Daily, 2=Commission)").grid(row=2, column=0, sticky="w", padx=10, pady=5)
  option_entry = tk.Entry(form)
  option_entry.grid(row=2, column=1, padx=10)

  tk.Label(form, text="Commission (e.g., 5/10)").grid(row=3, column=0, sticky="w", padx=10, pady=5)
  comm_entry = tk.Entry(form)
  comm_entry.grid(row=3, column=1, padx=10)

  tk.Label(form, text="Income").grid(row=5, column=0, sticky="w", padx=10, pady=5)
  income_entry = tk.Entry(form)
  income_entry.grid(row=5, column=1, padx=10)

  tk.Label(form, text="Worked Days").grid(row=4, column=0, sticky="w", padx=10, pady=5)
  days_entry = tk.Entry(form)
  days_entry.grid(row=4, column=1, padx=10)

  def submit():
      try:
          name = name_entry.get()
          rate = float(rate_entry.get())
          option = int(option_entry.get())

          if option not in [1, 2]:
              tk.messagebox.showerror("Invalid Option", "Please enter 1 or 2 for payment option.")
              return

          comm = comm_entry.get() if option == 2 else "5/10"
          income = float(income_entry.get())
          worked_days = int(days_entry.get())
        
          new_emp = Employee(name, rate, option, comm, worked_days, income)
          emp_list.append(new_emp)

          emp_data = {
              "name": name,
              "rate": rate,
              "option": option,
              "comm": comm,
              "income": income,
              "worked_days": worked_days
          }
          print(emp_data)
          collection.insert_one(emp_data)

          tk.messagebox.showinfo("Success", f"Added new employee: {name}")
          form.destroy()

      except ValueError:
          tk.messagebox.showerror("Input Error", "Please enter valid numeric values.")

  tk.Button(form, text="Submit", command=submit).grid(row=6, columnspan=2, pady=20)

def remove_employee_gui():
  form = tk.Toplevel(root)
  form.title("Remove Employee")
  form.geometry("400x200")

  tk.Label(form, text="Select Employee to Remove").grid(row=0, column=0, padx=10, pady=10)

  # Create display strings and mapping
  display_map = {}
  for emp in emp_list:
      display_str = f"{emp.name} | {'Daily' if emp.option == 1 else 'Commission'} | ${emp.income:.2f}"
      display_map[display_str] = emp

  selected_display = tk.StringVar()
  name_dropdown = ttk.Combobox(form, textvariable=selected_display, state="readonly")
  name_dropdown['values'] = list(display_map.keys())
  name_dropdown.grid(row=0, column=1, padx=10)

  def submit():
      display_str = selected_display.get()
      if not display_str:
          tk.messagebox.showerror("Selection Error", "Please select an employee.")
          return

      emp = display_map.get(display_str)
      if emp:
          emp_list.remove(emp)
          collection.delete_one({"name": emp.name})
          tk.messagebox.showinfo("Removed", f"Employee '{emp.name}' removed.")
          form.destroy()
      else:
          tk.messagebox.showerror("Not Found", "Selected employee not found.")

  tk.Button(form, text="Remove", command=submit).grid(row=1, columnspan=2, pady=20)


def update_employee_gui():
  form = tk.Toplevel(root)
  form.title("Update Employee")
  form.geometry("400x450")

  # Dropdown to select employee
  tk.Label(form, text="Select Employee").grid(row=0, column=0, padx=10, pady=10)
  selected_name = tk.StringVar()
  name_dropdown = ttk.Combobox(form, textvariable=selected_name, state="readonly")
  name_dropdown['values'] = [emp.name for emp in emp_list]
  name_dropdown.grid(row=0, column=1, padx=10)

  # Entry fields
  tk.Label(form, text="Daily Rate").grid(row=1, column=0, padx=10, pady=5)
  rate_entry = tk.Entry(form)
  rate_entry.grid(row=1, column=1, padx=10)

  tk.Label(form, text="Option (1=Daily, 2=Commission)").grid(row=2, column=0, padx=10, pady=5)
  option_entry = tk.Entry(form)
  option_entry.grid(row=2, column=1, padx=10)

  tk.Label(form, text="Commission").grid(row=3, column=0, padx=10, pady=5)
  comm_entry = tk.Entry(form)
  comm_entry.grid(row=3, column=1, padx=10)

  tk.Label(form, text="Worked Days").grid(row=4, column=0, padx=10, pady=5)
  days_entry = tk.Entry(form)
  days_entry.grid(row=4, column=1, padx=10)

  tk.Label(form, text="Income").grid(row=5, column=0, padx=10, pady=5)
  income_entry = tk.Entry(form)
  income_entry.grid(row=5, column=1, padx=10)

  def autofill_fields(event):
      name = selected_name.get()
      for emp in emp_list:
          if emp.name == name:
              rate_entry.delete(0, tk.END)
              rate_entry.insert(0, emp.rate)

              option_entry.delete(0, tk.END)
              option_entry.insert(0, emp.option)

              comm_entry.delete(0, tk.END)
              comm_entry.insert(0, emp.comm)

              days_entry.delete(0, tk.END)
              days_entry.insert(0, emp.worked_days)

              income_entry.delete(0, tk.END)
              income_entry.insert(0, emp.income)
              break

  name_dropdown.bind("<<ComboboxSelected>>", autofill_fields)

  def submit():
      name = selected_name.get()
      for emp in emp_list:
          if emp.name == name:
              try:
                  rate = float(rate_entry.get())
                  option = int(option_entry.get())
                  if option not in [1, 2]:
                      tk.messagebox.showerror("Invalid Option", "Please enter 1 or 2 for payment option.")
                      return

                  comm = comm_entry.get() if option == 2 else "5/10"
                  worked_days = int(days_entry.get())
                  income = float(income_entry.get())

                  # Update object
                  emp.rate = rate
                  emp.option = option
                  emp.comm = comm
                  emp.worked_days = worked_days
                  emp.income = income

                  # Update DB
                  collection.update_one(
                      {"name": name},
                      {"$set": {
                          "rate": rate,
                          "option": option,
                          "comm": comm,
                          "worked_days": worked_days,
                          "income": income
                      }}
                  )

                  tk.messagebox.showinfo("Updated", f"Employee '{name}' updated.")
                  form.destroy()
                  return

              except ValueError:
                  tk.messagebox.showerror("Input Error", "Please enter valid numeric values.")
                  return

      tk.messagebox.showerror("Not Found", f"No employee named '{name}' found.")

  tk.Button(form, text="Update", command=submit).grid(row=6, columnspan=2, pady=20)


def exit_program():
  root.destroy()

################################################################################

# Create buttons for each menu option
buttons = [
  ("View Employees", view_employees_gui),
  ("Calculate Payroll", calculate_payroll_gui),
  ("Add Employee", add_employee_gui),
  ("Remove Employee", remove_employee_gui),
  ("Update Employee", update_employee_gui),
  ("Exit", exit_program)
]

# Add buttons to the frame
for label, command in buttons:
  btn = tk.Button(button_frame, text=label, width=25, command=command)
  btn.pack(pady=5)

# keep the window displaying

def on_closing():
  print("Exiting Payroll Program...")
  root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()


