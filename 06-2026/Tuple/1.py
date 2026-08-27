'''
=====================================================================
QUESTION 1: EMPLOYEE SALARY ANALYSIS
====================================

A company wants to store employee details and generate salary reports using NamedTuple.

Fields:
emp_id, emp_name, department, salary

Requirements:

1. Read N employee details from the user and store them in a list of NamedTuples.

---

2. Display all employee details.

---

3. Find and display the employee with the highest salary.

---

4. Find and display the employee with the lowest salary.

---

5. Calculate and display the average salary of all employees.

---

6. Accept a department name from the user and display all employees belonging to that department.

---

Test Case:

Input:
Enter number of employees: 4

101 Rahul IT 50000
102 Priya HR 45000
103 Amit IT 70000
104 Neha Finance 60000

Enter department: IT

Expected Output:
Highest Salary Employee:
103 Amit IT 70000

Lowest Salary Employee:
102 Priya HR 45000

Average Salary:
56250.0

Employees in IT Department:
101 Rahul IT 50000
103 Amit IT 70000

=====================================================================
'''

from collections import namedtuple

Employee = namedtuple("Employee", "id name dept salary")

n = int(input("Enter number of employees: "))

emp_list = []

for i in range(n):
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    emp = Employee(id, name, dept, salary)
    emp_list.append(emp)

# Highest salary employee
high = emp_list[0]
for emp in emp_list:
    if emp.salary > high.salary:
        high = emp

print("\nHighest Salary Employee:")
print(high.id, high.name, high.dept, high.salary)

# Lowest salary employee
low = emp_list[0]
for emp in emp_list:
    if emp.salary < low.salary:
        low = emp

print("\nLowest Salary Employee:")
print(low.id, low.name, low.dept, low.salary)

# Average salary
total = 0
for emp in emp_list:
    total += emp.salary

avg = total / n

print("\nAverage Salary:")
print(avg)

# Department wise employees
d = input("\nEnter Department: ")

print("\nEmployees in", d, "Department:")

for emp in emp_list:
    if emp.dept.lower() == d.lower():
        print(emp.id, emp.name, emp.dept, emp.salary)