'''
5.
=========================================
LIBRARY ISBN MANAGER
=========================================

A library stores unique ISBN numbers of books.

Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit

Requirements:
- Use Set.
- Duplicate ISBNs are not allowed.'''

library = set()

while True:

    print("\n1. Add ISBN")
    print("2. Remove ISBN")
    print("3. Search ISBN")
    print("4. Display ISBN List")
    print("5. Count Books")
    print("6. Exit")

    choice = input("Enter your choice: ")

    match choice:

        case '1':
            isbn = int(input("Enter ISBN number to add: "))
            library.add(isbn)
            print("ISBN number added successfully")

        case '2':
            isbn = int(input("Enter ISBN number to remove: "))
            if isbn in library:
                library.remove(isbn)
                print("ISBN number removed successfully")
            else:
                print("ISBN number not found")

        case '3':
            search = int(input("Enter ISBN number to search: "))
            if search in library:
                print("ISBN number found")
            else:
                print("ISBN number not found")

        case '4':
            print("ISBN Numbers:")
            for num in library:
                print(num)

        case '5':
            print("Total Books:", len(library))

        case '6':
            print("Exiting program...")
            break

        case _:
            print("Invalid choice, try again")