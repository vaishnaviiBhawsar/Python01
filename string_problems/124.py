#124 Find the longest common subsequence of two strings. S1 = "AGGTAB", S2 = "GXTXAYB" "GTAB"

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = 0
j = 0
result = ""

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        result += s1[i]
        i += 1
        j += 1
    else:
        j += 1

print(result) 


