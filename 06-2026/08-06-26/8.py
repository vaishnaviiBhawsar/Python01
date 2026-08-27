'''8.
=========================================
ALLOWED CHARACTER VALIDATOR
=========================================

Allowed characters are:
A-Z, a-z, 0-9

Store allowed characters in a Frozen Set.

Menu:
1. Enter Username
2. Validate Username
3. Display Allowed Characters
4. Exit

Requirements:
- Use Frozen Set.
- Username should contain only allowed characters.
'''
allowed = frozenset(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    )

username = ""

while True:

    print('''
    1. Enter Username
    2. Validate Username
    3. Display Allowed Characters
    4. Exit  
''')

    choice = int(input("Enter your choice "))

    match choice:

        case 1:
            name = input("Enter username")

        case 2:
            valid = True

            for ch in name:
                if ch not in allowed:
                    valid = False
                    break

            if valid:
                print("Valid username")
            else:
                print("Invalid username")

        case 3:
             print("Allowed characters:")
             print("allowed")

        case 4:
            print("Exiting program")
            break

        case _:
            print("Invalid username")
