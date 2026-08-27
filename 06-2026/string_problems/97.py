#97 Check if two given strings appear at the end of each other (ignoring case). S1 = "abc", S2 = "Xabc" TRUE
s1 = input("Enter first string: ").lower()
s2 = input("Enter second string: ").lower()

if len(s1) > len(s2):
    small = s2
    large = s1
else:
    small = s1
    large = s2

end = ""

for i in range(len(large) - len(small), len(large)):
    end += large[i]

if end == small:
    print("TRUE")
else:
    print("FALSE")