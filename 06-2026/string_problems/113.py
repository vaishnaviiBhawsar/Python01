#113 Find the minimum number of insertions to make a string palindrome. S = "aebcbda" 2 (insert 'd', 'e' → "adebcbeda")

s = input("Enter string: ")

i = 0
j = len(s) - 1
count = 0

while i < j:
    if s[i] == s[j]:
        i += 1
        j -= 1
    else:
        count += 1
        i += 1   