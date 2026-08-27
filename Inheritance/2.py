'''ASSIGNMENT 2: Employee Payroll Management System (Method Overriding + Menu Driven)
Scenario
An IT company has three categories of employees.
Create a base class Employee.
Common Details
Employee ID
Name
Department
Derived Classes
FullTimeEmployee
Monthly Salary
Bonus
Salary Formula
Salary = Monthly Salary + Bonus
PartTimeEmployee
Hourly Rate
Total Hours Worked
Salary Formula
Salary = Hourly Rate × Hours
ContractEmployee
Project Name
Contract Amount
Salary Formula
Salary = Contract Amount
Functional Requirements
========== Payroll System ==========

1. Add Full Time Employee
2. Add Part Time Employee
3. Add Contract Employee
4. Display Full Time Salary
5. Display Part Time Salary
6. Display Contract Salary
7. Exit
Sample Input
Choice : 2

Employee ID : 205
Name : Aman Verma
Department : Testing

Hourly Rate : 350
Hours Worked : 160
Sample Output
Employee Added Successfully

Employee ID : 205
Name : Aman Verma
Department : Testing

Hourly Rate : 350
Hours Worked : 160

Total Salary : ₹56000'''

full = []
part = []
contract = []

class Employee:
    def __init__(self,id,name,department):
        self.id = id
        self.name = name
        self.department = department
    
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self,id,name,department,monthly_salary,bonus):
        super().__init__(id,name,department)
        self.monthly_salary = monthly_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.monthly_salary + self.bonus
     

class PartTimeEmployeee(Employee):
    def __init__(self,id,name,department,hourly_rate,total_hours):
          super().__init__(id,name,department)
          self.hourly_rate = hourly_rate
          self.total_hours = total_hours
    
    def calculate_salary(self):
        return  self.hourly_rate * self.total_hours

        
class ContractEmployee(Employee):
    def __init__(self,id,name,department,project_name,contract_amount):
        super().__init__(id,name,department)
        self.project_name = project_name
        self.contract_amount =  contract_amount
    
    def calculate_salary(self):
        return self.contract_amount
   

def employee():
    id = input("Enter id: ")
    name= input("Enter name: ")
    department = input("Enter department: ")
  
    return id,name,department


def fulltimeemployee():

    id,name,department = employee()

    monthly_salary = int(input("Enter monthly salary: "))
    bonus = int(input("Enter bonus: "))
    
    f = FullTimeEmployee(id,name,department,monthly_salary,bonus)
    full.append(f)

    print("Employee details added successfully")

def parttimeemployee():
      id,name,department = employee()

      hourly_rate = int(input("Enter hourly rate: "))
      total_hours = int(input("Enter total hours: "))

      p = PartTimeEmployeee(id,name,department,hourly_rate,total_hours)
      part.append(p)

      print("Employee details added successfully")

def contractemployee():
    id, name, department = employee()

    project_name = input("Enter Project Name: ")
    contract_amount = int(input("Enter Contract Amount: "))

    c = ContractEmployee(
        id,
        name,
        department,
        project_name,
        contract_amount
    )

    contract.append(c)

    print("Employee Added Successfully")


def display_fulltimeemployee():
    if len(full) == 0:
        print("No full time employee was found")
        return
    
    for f in full:
        print("\nEmployee id: ",f.id)
        print("Name: ",f.name)
        print("Department :", f.department)
        print("Monthly salary:",f.monthly_salary)
        print("Bonus:",f.bonus)
        print("Total Salary : ₹", f.calculate_salary())


def display_parttimeemployee():
      if len(part) == 0:
        print("No parttime employee was found")
        return
    
      for p in part:
        print("\nEmployee id: ",p.id)
        print("Name: ",p.name)
        print("Department :", p.department)
        print("Hourly Rate: ",p.hourly_rate)
        print("Total Work Hours: ",p.total_hours)
        print("Total Salary: ",p.calculate_salary())


def display_contractemployee():
    if len(contract) == 0:
        print("No Contract Employee Found")
        return

    for c in contract:
        print("\n----- Contract Employee -----")
        print("Employee ID      :", c.id)
        print("Name             :", c.name)
        print("Department       :", c.department)
        print("Project Name     :", c.project_name)
        print("Contract Amount  : ₹", c.contract_amount)
        print("Total Salary     : ₹", c.calculate_salary())


def main():
    while True:
        print("\n========== Payroll System ==========")
        print("1. Add Full Time Employee")
        print("2. Add Part Time Employee")
        print("3. Add Contract Employee")
        print("4. Display Full Time Salary")
        print("5. Display Part Time Salary")
        print("6. Display Contract Salary")
        print("7. Exit")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            fulltimeemployee()

        elif choice == 2:
            parttimeemployee()

        elif choice == 3:
            contractemployee()

        elif choice == 4:
            display_fulltimeemployee()

        elif choice == 5:
            display_parttimeemployee()

        elif choice == 6:
            display_contractemployee()

        elif choice == 7:
            print("Exiting Payroll System...")
            break

        else:
            print("Invalid Choice")


main()