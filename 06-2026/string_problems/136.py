#136 Check if two strings are one edit distance apart. S1 = "pale", S2 = "ple" TRUE


s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = j = 0
count = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
        j += 1
    else:
        count += 1

        if len(s1) > len(s2):
            i += 1
        elif len(s1) < len(s2):
            j += 1
        else:
            i += 1
            j += 1

# add remaining characters
count += (len(s1) - i) + (len(s2) - j)

if count == 1:
    print("TRUE")
else:
    print("FALSE")