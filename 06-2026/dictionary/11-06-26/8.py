''' 8.

=========================================
LIBRARY BOOK ISSUE TRACKER
==========================

A library records issued books.

books = [
"Python",
"Java",
"Python",
"C++",
"Java",
"Python"
]

Write a program to:

* Count how many times each book was issued.

Sample Output:
{
'Python':3,
'Java':2,
'C++':1
}

---
'''

n = int(input("Enter number of book issues: "))

books = []

for i in range(n):
    books.append(input("Enter book name: "))

c = {}

for book in books:
    c[book] = c.get(book, 0) + 1

print(c)