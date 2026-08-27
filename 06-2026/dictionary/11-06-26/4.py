'''
4.

=========================================
STUDENT GRADE ANALYSIS
======================

Store student marks in a dictionary.

students = {
"Ajay":78,
"Ravi":92,
"Neha":85,
"Aman":65
}

Write a program to:

* Find the student with highest marks.
* Find the student with lowest marks.

Sample Output:
Highest Marks : Ravi 92
Lowest Marks : Aman 65
'''

students = {
"Ajay":78,
"Ravi":92,
"Neha":85,
"Aman":65
}

highest_name = ""
lowest_name = ""

highest = 0
lowest = 101

for name ,marks in students.items():
    if marks > highest:
        highest = marks
        highest_name = name

    if marks < lowest:
        lowest = marks
        lowest_name = name 

print("Highest Marks :",highest_name,highest)
print("Lowest Marks :",lowest_name,lowest)
