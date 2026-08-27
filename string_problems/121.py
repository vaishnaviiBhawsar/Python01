#121 Check if a string contains only binary digits (0/1). S1 = "1010", S2 = "102" S1: True, S2: False


s = input("Enter string: ")

valid = True

for ch in s:
    if ch != '0' and ch != '1':
        valid = False
        break

if valid:
    print("True")
else:
    print("False")


