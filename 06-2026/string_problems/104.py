#104 Check if a string contains balanced brackets of all types ((), {}, []). S = "{[()]}" TRUE

s = input("Enter string: ")

stack = []
balanced = True

for ch in s:
    if ch in "({[":
        stack.append(ch)

    elif ch in ")}]":
        if len(stack) == 0:
            balanced = False
            break

        top = stack.pop()

        if (ch == ')' and top != '(') or \
           (ch == '}' and top != '{') or \
           (ch == ']' and top != '['):
            balanced = False
            break

if len(stack) != 0:
    balanced = False

if balanced:
    print("TRUE")
else:
    print("FALSE")