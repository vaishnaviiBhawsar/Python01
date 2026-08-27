'''Question 1: Employee Salary Management System
Scenario

A company wants to automate employee salary calculations. The HR department needs a system that calculates the gross salary of an employee by including allowances.

Requirements

Create a class named Employee with the following attributes:

employee_id
employee_name
basic_salary

Initialize the values using a constructor.

Calculations
HRA = 20% of Basic Salary
DA = 15% of Basic Salary
Gross Salary = Basic Salary + HRA + DA
Sample Input
Enter Employee ID : E101
Enter Employee Name : Rahul Sharma
Enter Basic Salary : 50000
Sample Output
------ Employee Salary Details ------
Employee ID      : E101
Employee Name    : Rahul Sharma
Basic Salary     : 50000.0
HRA              : 10000.0
DA               : 7500.0
Gross Salary     : 67500.0'''

class Employee:

    def __init__(self,employee_id,employee_name,basic_salary):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary

    def gross_salary(self):
        self.HRA = 0.20 * self.basic_salary
        self.DA = 0.15 * self.basic_salary  
        self.gross =  self.basic_salary + self.HRA + self.DA

    def display(self):
        print("------ Employee Salary Details ------","\nEmployee ID     :",self.employee_id,"\nEmployee name   :",self.employee_name,"\nSalary       :",self.basic_salary,"\nHRA      :",self.HRA,"\nDA      :",self.DA, "\nGross Salary    :",self.gross)   



employee_id = input("Enter employee id ")
employee_name = input("employee name: ")
basic_salary = float(input("basic salary: "))

e1 = Employee(employee_id,employee_name,basic_salary)
e1.gross_salary()
e1.display()