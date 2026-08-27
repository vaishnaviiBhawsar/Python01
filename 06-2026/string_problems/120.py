#120 Find the longest substring containing only vowels. S = "abaeiouy" "aeiou"


s = input("Enter string: ")

vowels = "aeiou"
longest = ""

for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        if s[j] in vowels:
            sub += s[j]
            if len(sub) > len(longest):
                longest = sub
        else:
            break

print(longest)