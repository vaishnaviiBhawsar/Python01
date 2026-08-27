'''1.
STUDENT RESULT MANAGEMENT SYSTEM

Scenario:

A college examination department wants to automate the process of generating student results. The staff should be able to enter student details, calculate marks, determine grades, and display a complete report card using a menu-driven application.

Develop a Python program using multiple user-defined functions and a menu-driven approach to perform the following operations.

MENU

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit

Functional Requirements

1. Add Student Details

   * Student Name
   * Roll Number
   * Marks of 5 Subjects

2. Calculate Total Marks

3. Calculate Percentage

4. Find Grade

5. Display Complete Result

6. Find Highest Subject Mark

7. Find Lowest Subject Mark

8. Exit

Grade Criteria

Percentage        Grade

90 - 100          A+
80 - 89           A
70 - 79           B
60 - 69           C
50 - 59           D
Below 50          Fail

Constraints

* Marks should be between 0 and 100.
* Display an appropriate message for invalid marks.
* The program should continue until the user chooses Exit.

Sample Input / Output

*** STUDENT RESULT MANAGEMENT ***

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Result
6. Find Highest Mark
7. Find Lowest Mark
8. Exit

Enter Choice : 1

Enter Student Name : Ajay
Enter Roll Number : 101

Enter Mark 1 : 78
Enter Mark 2 : 85
Enter Mark 3 : 92
Enter Mark 4 : 88
Enter Mark 5 : 77

Student details added successfully.

Enter Choice : 2

Total Marks = 420

Enter Choice : 3

Percentage = 84.0

Enter Choice : 4

Grade = A

Enter Choice : 6

Highest Mark = 92

Enter Choice : 7

Lowest Mark = 77

Enter Choice : 5

----------- RESULT CARD -----------

Name        : Ajay
Roll Number : 101

Marks
Subject 1 : 78
Subject 2 : 85
Subject 3 : 92
Subject 4 : 88
Subject 5 : 77

Total Marks : 420
Percentage  : 84.0
Grade       : A
Highest Mark: 92
Lowest Mark : 77

Enter Choice : 8

Thank You. Program Terminated.

Important Instructions

1. The solution must be developed using multiple user-defined functions.
2. Use appropriate parameters wherever data needs to be passed between functions.
3. Use return statements wherever a function needs to send a result back to the caller.
4. Avoid using unnecessary global variables.
5. Implement the application using a menu-driven approach.
6. Perform proper input validation.
7. Write meaningful function names and maintain proper code readability.

'''
   
def add_student():
    name = input("Enter Student Name : ")
    rollno = int(input("Enter Roll Number : "))

    marks = []

    for i in range(1, 6):
        while True:
            m = int(input(f"Enter Mark {i} : "))
            if m >= 0 and m <= 100:
                marks.append(m)
                break
            else:
                print("Invalid Marks! Marks should be between 0 and 100.")

    print("Student details added successfully.")
    return name, rollno, marks


def total_marks(marks):
    return sum(marks)


def percentage(marks):
    return sum(marks) / len(marks)

def grade(per):
    if per >= 90:
        return "A+"

    elif per >= 80:
        return "A"

    elif per >= 70:
        return "B"

    elif per >= 60:
        return "C"

    elif per >= 50:
        return "D"

    else:
        return "Fail"


def highest_mark(marks):
    return max(marks)


def lowest_mark(marks):
    return min(marks)


def display_result(name, rollno, marks):
    total = total_marks(marks)
    per = percentage(marks)
    grd = grade(per)
    high = highest_mark(marks)
    low = lowest_mark(marks)

    print("\n----------- RESULT CARD -----------")
    print("Name        :", name)
    print("Roll Number :", rollno)

    print("\nMarks")
    for i, m in enumerate(marks, 1):
        print(f"Subject {i} : {m}")

    print("\nTotal Marks :", total)
    print("Percentage  :", per)
    print("Grade       :", grd)
    print("Highest Mark:", high)
    print("Lowest Mark :", low)


name = ""
rollno = 0
marks = []

while True:

    print("\n*** STUDENT RESULT MANAGEMENT ***")
    print("1. Add Student Details")
    print("2. Calculate Total Marks")
    print("3. Calculate Percentage")
    print("4. Find Grade")
    print("5. Display Complete Result")
    print("6. Find Highest Subject Mark")
    print("7. Find Lowest Subject Mark")
    print("8. Exit")

    choice = int(input("\nEnter Choice : "))

    match choice:

        case 1:
            name, rollno, marks = add_student()

        case 2:
            if marks:
                print("Total Marks =", total_marks(marks))
            else:
                print("Please add student details first.")

        case 3:
            if marks:
                print("Percentage =", percentage(marks))
            else:
                print("Please add student details first.")

        case 4:
            if marks:
                per = percentage(marks)
                print("Grade =", grade(per))
            else:
                print("Please add student details first.")

        case 5:
            if marks:
                display_result(name, rollno, marks)
            else:
                print("Please add student details first.")

        case 6:
            if marks:
                print("Highest Mark =", highest_mark(marks))
            else:
                print("Please add student details first.")

        case 7:
            if marks:
                print("Lowest Mark =", lowest_mark(marks))
            else:
                print("Please add student details first.")

        case 8:
            print("Thank You. Program Terminated.")
            break

        case _:
            print("Invalid Choice! Please try again.")