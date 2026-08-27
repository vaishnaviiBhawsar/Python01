#116 Check if a string is a valid shuffle of two other strings. S1 = "xy", S2 = "12", S3 = "x1y2" TRUE

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")
s3 = input("Enter S3: ")

i = j = 0
valid = True

if len(s3) != len(s1) + len(s2):
    valid = False
else:
    for k in s3:
        if i < len(s1) and k == s1[i]:
            i += 1
        elif j < len(s2) and k == s2[j]:
            j += 1
        else:
            valid = False
            break

if valid and i == len(s1) and j == len(s2):
    print("TRUE")
else:
    print("FALSE")