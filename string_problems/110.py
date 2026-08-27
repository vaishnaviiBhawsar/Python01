#110 Find the lexicographically largest substring of length k. S = "banana", k = 3 "nan"

s = input("Enter string: ")
k = int(input("Enter k: "))

largest = ""

for i in range(len(s) - k + 1):

    sub = ""

    for j in range(i, i + k):
        sub += s[j]

    if largest == "" or sub > largest:
        largest = sub

print(largest)