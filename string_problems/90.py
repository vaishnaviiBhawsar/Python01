#90 Remove adjacent duplicates recursively. S = "azxxzy" "ay"

s = input("Enter string: ")

while True:
    res = ""
    i = 0
    changed = False

    while i < len(s):
        if i < len(s) - 1 and s[i] == s[i + 1]:
            ch = s[i]
            changed = True

            while i < len(s) and s[i] == ch:
                i += 1
        else:
            res += s[i]
            i += 1

    s = res

    if not changed:
        break

print(s)