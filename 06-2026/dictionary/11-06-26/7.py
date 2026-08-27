'''
7.

=========================================
ONLINE EXAM RESULT SYSTEM
=========================

Store student marks in a dictionary.

results = {
"Ajay":88,
"Ravi":45,
"Neha":76,
"Aman":39
}

Write a program to:

* Display names of students who passed.
  (Passing Marks = 50)

Sample Output:
Ajay
Neha
Ravi
'''

result =  {}

n = int(input("Enter number of students"))

for i in range(n):
     name = input("Enter name: ")
     marks = int(input("Enter marks: "))
     result[name] = marks
     
for name in result:
     if result[name] >= 50:
          print(name)
          

