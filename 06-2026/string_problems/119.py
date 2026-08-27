#119 Find the smallest substring containing all vowels. S = "aeiouy" "aeiou"

s = input("Enter string: ")

vowels = "aeiou"
smallest = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]

        ok = True
        for v in vowels:
            if v not in sub:
                ok = False
                break

        if ok:
            if smallest == "" or len(sub) < len(smallest):
                smallest = sub

print(smallest)