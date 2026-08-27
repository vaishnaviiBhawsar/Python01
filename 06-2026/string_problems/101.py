#101 Check if a string is a valid palindrome ignoring spaces and punctuation. S = "A man, a plan, a canal: Panama" TRUE

s = input("Enter string: ").lower()

orig = ""

for i in s:
    if i >= 'a' and i <= 'z':
        orig += i

rev = ""

for i in range(len(orig) - 1, -1, -1):
    rev += orig[i]

if orig == rev:
    print("True")
else:
    print("False")