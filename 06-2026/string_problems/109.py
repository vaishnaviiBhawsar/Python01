'''109 Find the lexicographically smallest substring of length k. S = "banana", k = 3 "ana"
'''

s = input("Enter string: ")
k = int(input("Enter k: "))

smallest = ""

for i in range(len(s) - k + 1):

    sub = ""

    for j in range(i, i + k):
        sub += s[j]

    if smallest == "" or sub < smallest:
        smallest = sub

print(smallest)

