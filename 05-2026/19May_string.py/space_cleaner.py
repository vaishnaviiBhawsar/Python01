'''
3.  Smart Chat Message Cleaner

A social media company noticed that users often enter messages with
unnecessary spaces. To improve readability and storage efficiency, the
system should remove extra spaces and keep only a single space between
words.

Input: Enter message: Java is easy

Output: Cleaned Message: Java is easy  '''


msg = input("Enter message: ")

i = 0
space = 0
cleaned = ""

while i < len(msg):

    if msg[i] != " ":
        cleaned = cleaned + msg[i]
        space = 0

    else:
        if space == 0:
            cleaned = cleaned + " "
            space = 1

    i = i + 1

print("Cleaned Message:", cleaned)



'''Using methods

msg = input("Enter message: ")

text = msg.split()

cleaned = " ".join(text)

print("Cleaned Message:", cleaned)
'''