#115 Find the edit distance (Levenshtein distance) between two strings. S1 = "kitten", S2 = "sitting" 3
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

i = 0
j = 0
count = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
        j += 1
    else:
        count += 1

        # try all 3 possibilities in simple way
        if len(s1) > len(s2):
            i += 1   # delete
        elif len(s1) < len(s2):
            j += 1   # insert
        else:
            i += 1
            j += 1  # replace

# remaining characters
count += (len(s1) - i) + (len(s2) - j)

print(count)
