#148 Find the first recurring substring of length k. S = "abcab", k = 2 "ab"
'''
s = input("Enter string: ")
k = int(input("Enter k: "))

found = False

for i in range(len(s) - k + 1):

    sub = ""

    for j in range(i, i + k):
        sub += s[j]

    for x in range(i + 1, len(s) - k + 1):

        temp = ""

        for y in range(x, x + k):
            temp += s[y]

        if sub == temp:
            print(sub)
            found = True
            break

    if found:
        break

if not found:
    print("No recurring substring")'''



s = input("Enter string: ")
k = int(input("Enter k: "))

for i in range(len(s) - k + 1):
    sub = s[i:i+k]

    if s.count(sub) > 1:
        print(sub)
        break
else:
    print("No recurring substring")




