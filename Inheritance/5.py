'''ASSIGNMENT 5: School ERP System (Hierarchical Inheritance)
Scenario
A school is developing an ERP system.
Every person has common information.
Base Class
Person
Name
Age
Address

Derived Classes
Student
Roll Number
Course
Marks

Teacher
Employee ID
Subject
Salary

Principal
Office Number
Experience
Qualification

Functional Requirements
========== School ERP ==========
1. Add Student
2. Add Teacher
3. Add Principal
4. Display Student
5. Display Teacher
6. Display Principal
7. Exit
Sample Input
Choice : 1

Roll Number : 102
Name : Riya Sharma
Age : 20
Address : Indore

Course : Python Full Stack
Marks : 89
Sample Output
----------- Student Details -----------

Roll Number : 102
Name : Riya Sharma
Age : 20
Address : Indore

Course : Python Full Stack
Marks : 8'''

students = []
teachers = []
principals = []

class Person :
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address = address

class Student(Person):
    def __init__(self,name,age,address,roll_no,course,marks):
        super().__init__(name,age,address)
        self.roll_no = roll_no
        self.course = course
        self.marks = marks

class Teacher(Person):
    def __init__(self,name,age,address,emp_id,subject,salary):
        super().__init__(name,age,address)
        self.emp_id = emp_id
        self.subject = subject
        self.salary = salary

class Principal(Person):
    def __init__(self,name,age,address,office_no,experience,qualification):
        super().__init__(name,age,address)
        self.office_no = office_no
        self.experience = experience
        self.qualification = qualification


def person():
    name = input("Enter name: ")
    age = int(input("Entr age: "))
    address = input("Enter address: ")

    return name ,age, address

def add_student():
    name,age,address = person()

    roll_no = int(input("Enter roll no: "))
    course = input("Enter course: ")
    marks = int(input("Enter marks: "))


    s = Student(
           name,
           age,
           address,
           roll_no,
           course,
           marks
       )
   
    students.append(s)
    print("Students details added successfully")

def add_teacher():
    name,age,address = person()

    emp_id = input("Enter emp id: ")
    subject = input("Enter subject: ")
    salary = int(input("Enter salary: "))

    t = Teacher(
        name,
        age,
        address,
        emp_id,
        subject,
        salary
    )

    teachers.append(t)
    print("Teachers details added successfully")


def add_principal():

    name,age,address = person()

    office_no = int(input("Enter office no: "))
    experience = input("Enter experience: ", )
    qualification = input("Enter qualification: ")

    p = Principal(
        name,
        age,
        address,
        office_no,
        experience,
        qualification
    )

    principals.append(p)
    print("Principals details added successfully")

def display_student():

    if len(students) == 0:
        print("No student details found")
        return

    for s in students:
        print("\n----------- Student Details -----------")
        print("Roll Number : ", s.roll_no)
        print("Name :",s.name)
        print("Age : ",s.age)
        print("Address : ", s.address)
        print("\nCourse : " , s.course)
        print("Marks : ", s.marks)

def display_teacher():
    if len(teachers) == 0:
        print("No Teacher Record Found")
        return

    for t in teachers:
        print("\n----------- Teacher Details -----------")
        print("Employee ID :", t.emp_id)
        print("Name :", t.name)
        print("Age :", t.age)
        print("Address :", t.address)
        print("Subject :", t.subject)
        print("Salary : ₹", t.salary)


def display_principal():
    if len(principals) == 0:
        print("No Principal Record Found")
        return

    for p in principals:
        print("\n----------- Principal Details -----------")
        print("Office Number :", p.office_no)
        print("Name :", p.name)
        print("Age :", p.age)
        print("Address :", p.address)
        print("Experience :", p.experience, "Years")
        print("Qualification :", p.qualification)

def main():
    while True:
        print('''
        ========== School ERP ==========
        1. Add Student
        2. Add Teacher
        3. Add Principal
        4. Display Student
        5. Display Teacher
        6. Display Principal
        7. Exit
        ''')

        choice = int(input("Enter choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            add_teacher()
        elif choice == 3:
            add_principal()
        elif choice == 4:
            display_student()
        elif choice == 5:
            display_teacher()
        elif choice == 6:
            display_principal()
        elif choice == 7:
            print("Exit")
        else:
            print("Invalid choice")

main()