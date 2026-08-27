#129 Find the smallest window containing all distinct characters. S = "aabcbde" "abcbde"

s = input("Enter string: ")

# Count distinct characters
distinct = ""

for ch in s:
    if ch not in distinct:
        distinct += ch

required = len(distinct)    

smallest = s

for i in range(len(s)):
    chars = ""

    for j in range(i, len(s)):
        if s[j] not in chars:
            chars += s[j]

        if len(chars) == required:
            window = s[i:j+1]

            if len(window) < len(smallest):
                smallest = window

            break

print(smallest)