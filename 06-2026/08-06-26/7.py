'''7.
=========================================
MISSING ALPHABET FINDER
=========================================

Enter a sentence and find which
alphabets are missing.

Menu:
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit

Requirements:
- Use Set containing a-z.
'''

sentence = ""

while True:
    print('''
    1. Enter Sentence
    2. Display Missing Alphabets
    3. Count Missing Alphabets
    4. Exit ''')

    choice = int(input("Enter your choice"))

    match choice:
    
        case 1:
            sentence = input("Enter sentence")

        case 2:
            alphabet = set("abcdefghijklmnopqrstuvwxyz")
            entered = set(sentence.lower())

            missing = alphabet - entered

            print("Missing Alphabets:",missing)

        case 3:
            print("Count of Missing Alphabets", len(missing))

        case 4:
            print("Exciting program")
            break

        case 5:
            print("Invalid choice")

