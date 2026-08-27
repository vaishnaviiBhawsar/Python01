'''
6.

=========================================
COMMON CHARACTER FINDER
=========================================

Enter two strings and find common characters.

Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit

Example:
String1: python
String2: typhoon

Output:
{p, t, h, o, n}'''

s1 = ""
s2 = ""
while True:

    print("1. Enter First String")
    print("2. Enter Second String")
    print("3. Display Common Characters")
    print("4. Count Common Characters")
    print("5. Exit")

    choice = int(input("Enter your choice"))
    
    match choice:
        case 1:
            s1=input("Enter first string: ")

        case 2:
            s2 = input("Enter second string:") 

        case 3:
            print("common characters:",set(s1) & set(s2))
     
        case 4:
            print("Count of common characters:",len(set(s1) & set(s2)))

        case 5:
            print("Exiciting program")
            break

        case _:
            print("Invalid choice")