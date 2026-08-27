#103 Check if a string contains balanced parentheses. S = "((()))" TRUE

s = input("Enter string: ")

count = 0
balanced = True

for i in s:

    if i == '(':
        count += 1

    elif i == ')':
        count -= 1

    if count < 0:
        balanced = False
        break

if count == 0 and balanced:
    print("TRUE")
else:
    print("FALSE")