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

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27018")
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

# Function to add a new employee
def add_employee():
  while True:
    name = input("Enter employee name: ")
    try:
      rate = float(input("Enter daily pay rate (e.g., 150 for daily rate): "))
      option = int(input("Enter option (1 for daily rate, 2 for commission): "))
      if option not in [1, 2]:
        print("Invalid option. Please enter 1 or 2.")
        continue
      comm = input("Enter commission (e.g., 5/10) or leave blank if not applicable: ") if option == 2 else ""
      worked_days = int(input("Enter number of worked days: ")) if option == 1 else 0
      income = float(input("Enter income amount: ")) if option == 2 else 0
      break
    except ValueError:
      print("Invalid input. Please enter numeric values where required.")

  new_emp = Employee(name, rate, option, comm, worked_days, income)
  emp_list.append(new_emp)
  # Also add to MongoDB
  emp_data = {
      "name": name,
      "rate": rate,
      "option": option,
      "comm": comm,
      "worked_days": worked_days,
      "income": income
  }
  collection.insert_one(emp_data)
  print(f"Added new employee: {name}")

# Function to remove an employee
def remove_employee():
  name = input("Enter the name of the employee to remove: ")
  # Remove from emp_list
  removed = False
  for emp in emp_list[:]:
      if emp.name == name:
          emp_list.remove(emp)
          removed = True
          break
  # Remove from MongoDB
  result = collection.delete_one({"name": name})
  if removed and result.deleted_count > 0:
      print(f"Employee '{name}' removed successfully.")
  elif removed:
      print(f"Employee '{name}' removed from local list, but not found in database.")
  else:
      print(f"Employee '{name}' not found.")

def update_employee():
  name = input("Enter the name of the employee to update: ")
  for emp in emp_list:
    if emp.name == name:
      print(f"Found employee: {emp.name}")
      print("Which field do you want to update?")
      print("1. Name")
      print("2. Daily Pay Rate")
      print("3. Option (1 for daily rate, 2 for commission)")
      print("4. Commission")
      print("5. Worked Days")
      print("6. Income")
      field_choice = input("Enter the number of the field to update: ")

      if field_choice == "1":
          new_value = input("Enter new name: ")
          collection.update_one({"name": name}, {"$set": {"name": new_value}})
          emp.name = new_value
      elif field_choice == "2":
          new_value = float(input("Enter new daily pay rate: "))
          collection.update_one({"name": name}, {"$set": {"rate": new_value}})
          emp.rate = new_value
      elif field_choice == "3":
          new_value = int(input("Enter new option (1 or 2): "))
          collection.update_one({"name": name}, {"$set": {"option": new_value}})
          emp.option = new_value
      elif field_choice == "4":
          new_value = input("Enter new commission (e.g., 5/10): ")
          collection.update_one({"name": name}, {"$set": {"comm": new_value}})
          emp.comm = new_value
      elif field_choice == "5":
          new_value = int(input("Enter new number of worked days: "))
          collection.update_one({"name": name}, {"$set": {"worked_days": new_value}})
          emp.worked_days = new_value
      elif field_choice == "6":
          new_value = float(input("Enter new income amount: "))
          collection.update_one({"name": name}, {"$set": {"income": new_value}})
          emp.income = new_value
      else:
          print("Invalid choice.")
          return
      emp.display_info()
      print("Employee updated successfully.")
      return
  print(f"Employee '{name}' not found.")

# Function to calculate pay based on option
def calculate_pay(option, rate, comm, days=0, sales=2500):
  if option == 1:  # Daily rate
    pay = rate * days
  elif option == 2:  # Commission
    # Split the commission string into two parts
    split_comm = comm.split('/')
    if len(split_comm) == 2:
      comm_rate = float(split_comm[0]) / float(split_comm[1])
      #print(comm_rate)
      pay = sales * comm_rate
    else:
      raise ValueError("Invalid commission format. Use 'X/Y' format.")
  return pay

# Payroll program function
def Payroll_program():
  #code here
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
while True:
  print("\nPayroll Menu:")
  print("1. View Employees")
  print("2. Calculate Payroll")
  print("3. Add Employee")
  print("4. Remove Employee")
  print("5. Update Employee")
  print("6. Exit")
  choice = input("Enter your choice: ")

  if choice == "1":
    # Code to view employees
    print("Viewing employees...")
    for emp in emp_list:
      emp.display_info()
  elif choice == "2":
    # Code to calculate payroll
    Payroll_program()
  elif choice == "3":
    print("Adding a new employee...")
    add_employee()
  elif choice == "4":
    print("Removing an employee...")
    remove_employee()
  elif choice == "5":
    print("Updating an employee...")
    update_employee()
  elif choice == "6":
    print("Exiting program.")
    break
  else:
    print("Invalid choice. Please try again.")