#81 Generate a hash code or UUID. S = "test" Hash: 3556498 (Example hash code)

import uuid

while True:
    print("""
=================================
HASH CODE / UUID GENERATOR
=================================
1. Generate Hash Code
2. Generate UUID
3. Exit
""")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        s = input("Enter a string: ")
        print("Hash Code:", hash(s))

    elif ch == 2:
        print("UUID:", uuid.uuid4())

    elif ch == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")