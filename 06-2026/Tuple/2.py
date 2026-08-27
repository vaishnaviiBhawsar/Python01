'''
QUESTION 2: STUDENT RESULT PROCESSING
=====================================

A training institute wants to manage student records using NamedTuple.

Fields:
roll_no, name, course, marks

Requirements:

1. Read N student records from the user and store them in a list of NamedTuples.

---

2. Display all student details.

---

3. Find and display the topper of the class.

---

4. Count and display the number of students scoring above 80 marks.

---

5. Calculate and display the average marks.

---

6. Accept a course name from the user and display all students enrolled in that course.

---

Test Case:

Input:
Enter number of students: 4

1 Ravi Python 85
2 Anjali Java 78
3 Karan Python 92
4 Pooja Testing 88

Enter course: Python

Expected Output:
Topper:
3 Karan Python 92

Students Above 80:
3

Average Marks:
85.75

Students in Python Course:
1 Ravi Python 85
3 Karan Python 92'''

from collections import namedtuple

Student = namedtuple("Student", "rollNo name course marks")

n = int(input("Enter number of Students: "))

students_list = []

for i in range(n):
    rollNo = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))

    s = Student(rollNo, name, course, marks)
    students_list.append(s)

# Topper
topper = students_list[0]

for s in students_list:
    if s.marks > topper.marks:
        topper = s

print("\nTopper:")
print(topper.rollNo, topper.name, topper.course, topper.marks)

# Students above 80
count = 0

for s in students_list:
    if s.marks > 80:
        count += 1

print("\nStudents Above 80:")
print(count)

# Average Marks
total = 0

for s in students_list:
    total += s.marks

avg = total / n

print("\nAverage Marks:")
print(avg)

# Course wise students
c = input("\nEnter Course: ")

print("\nStudents in", c, "Course:")

for s in students_list:
    if s.course.lower() == c.lower():
        print(s.rollNo, s.name, s.course, s.marks)