'''Assignment 5:

Create a parent class Employee with a method calculateSalary() that prints "Base salary calculation for Employee."

Create subclasses:

Manager that overrides calculateSalary() to add a bonus to the base salary.

Developer that overrides calculateSalary() to calculate salary based on hours worked.

Demonstrate the overridden method in the Main class by creating an array of Employee objects and calling calculateSalary() on each.'''

class Employee:
    def calculateSalary(self):
        print("Base salary calculation for Employee.")

class Manager(Employee):
    def __init__(self,salary,bonus):
        self.salary = salary
        self.bonus = bonus

    def calculateSalary(self):
        return self.salary + self.bonus

class Developer(Employee):
    def __init__(self,salary,hours):
        self.salary = salary
        self.hours = hours

    def calculateSalary(self):
        return self.salary * self.hours


employees = [
    Employee(),
    Manager(5000,1000),
    Developer(100,4)]

for employee in employees:
    if isinstance(employee ,Employee) and type(employee) == Employee:
        employee.calculateSalary()
    else:
        print("Salary:" ,employee.calculateSalary())
