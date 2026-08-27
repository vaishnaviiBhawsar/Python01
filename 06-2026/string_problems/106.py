#106 Generate all subsequences of a string. S = "ab" "", "a", "b", "ab"

s = input("Enter string: ")

print('""')

for i in range(len(s)):
    print(s[i])

for i in range(len(s)):
    sub = s[i]
    for j in range(i + 1, len(s)):
        sub += s[j]
        print(sub)