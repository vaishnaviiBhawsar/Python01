139 Check if a string can be segmented into valid dictionary words. S = "applepenapple", Dict = ["apple", "pen"] TRUE


s = input("Enter string: ")
words = ["apple", "pen"]

i = 0
valid = True

while i < len(s):
    found = False

    for w in words:
        if s[i:i+len(w)] == w:
            i += len(w)
            found = True
            break

    if not found:
        valid = False
        break

if i == len(s) and valid:
    print("TRUE")
else:
    print("FALSE")