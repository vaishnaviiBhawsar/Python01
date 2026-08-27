'''
QUESTION 5: LIBRARY BOOK RECORDS
================================

A library maintains book information using NamedTuple.

Fields:
book_id, title, author, price

Requirements:

1. Read N book records from the user and store them in a list of NamedTuples.

---

2. Display all book details.

---

3. Find and display the most expensive book.

---

4. Search books by author name.

---

5. Calculate and display the average price of all books.

---

Test Case:

Input:
Enter number of books: 4

B101 Python Basics John 450
B102 Java Programming James 550
B103 Data Science John 700
B104 SQL Guide Smith 300

Enter Author Name: John

Expected Output:
Most Expensive Book:
B103 Data Science John 700

Average Book Price:
500.0

Books Written By John:
B101 Python Basics John 450
B103 Data Science John 700
'''
from collections import namedtuple

# Create NamedTuple
Book = namedtuple("Book", ["book_id", "title", "author", "price"])

# Read number of books
n = int(input("Enter number of books: "))

books = []

# Read book records
for i in range(n):
    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    price = float(input("Enter Price: "))

    books.append(Book(book_id, title, author, price))

# Display all book details
print("\nAll Book Details:")
for book in books:
    print(book.book_id, book.title, book.author, book.price)

# Find most expensive book
expensive_book = max(books, key=lambda x: x.price)

print("\nMost Expensive Book:")
print(expensive_book.book_id,
      expensive_book.title,
      expensive_book.author,
      expensive_book.price)

# Search books by author
author_name = input("\nEnter Author Name: ")

print(f"\nBooks Written By {author_name}:")
for book in books:
    if book.author.lower() == author_name.lower():
        print(book.book_id,
              book.title,
              book.author,
              book.price)

# Calculate average price
total_price = sum(book.price for book in books)
average_price = total_price / len(books)

print("\nAverage Book Price:")
print(average_price) 