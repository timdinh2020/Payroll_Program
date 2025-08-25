# Employee class definition
# This class represents an employee with attributes like name, rate, option, and split
class Employee:
  def __init__(self, name, rate=200, option=1, comm="6/4", check=0, income=0, worked_days=0):
    self.name = name
    self.option = option #option 1 for daily rate and option 2 for commission
    self.rate = rate # daily rate
    self.comm = comm # commission
    self.income = income # total income for the employee
    self.worked_days = worked_days # number of days worked (only for option 1)

  def display_info(self):
    if self.option == 1:
      option = "Daily Rate"
      print(f"\nName: {self.name}, option: {option}, ${self.rate}, income: {self.income}, worked days: {self.worked_days}")
    elif self.option == 2:
      option = "Commission"
      print(f"\nName: {self.name}, option: {option}, {self.comm}, income: {self.income}, worked days: {self.worked_days}")
    else:
      option = "Invalid"
      print("Error")
  
  def return_info(self):
    if self.option == 1:
      option = "Daily Rate"
      return f"\nName: {self.name}, option: {option}, ${self.rate}, income: {self.income}, worked days: {self.worked_days}"
    elif self.option == 2:
      option = "Commission"
      return f"\nName: {self.name}, option: {option}, {self.comm}, income: {self.income}, worked days: {self.worked_days}"
    else:
      option = "Invalid"
      return "Error"

  def change_name(self, new_name):
    self.name = new_name
  def change_rate(self, new_rate):
    self.rate = new_rate
  def change_option(self, new_option):
    self.option = new_option
  def change_comm(self, new_comm):
    self.comm = new_comm
  def change_income(self, new_income):
    self.income = new_income
  def change_worked_days(self, new_days):
    self.worked_days = new_days