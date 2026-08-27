#125 Find the shortest common supersequence of two strings. S1 = "AGGTAB", S2 = "GXTXAYB" "AGGXTXAYB"

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = j = 0
result = ""

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        result += s1[i]
        i += 1
        j += 1
    else:
        result += s1[i]
        i += 1

# add remaining characters
while i < len(s1):
    result += s1[i]
    i += 1

while j < len(s2):
    result += s2[j]
    j += 1

print(result)