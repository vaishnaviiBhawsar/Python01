#102 Reverse a string using recursion. S = "abc" "cba"

s = input("Enter string: ")

rev = ""

for i in range(len(s) - 1, -1, -1):
    rev += s[i]

print(rev)
#-------------------------------------------
s = input("Enter string: ")

rev = lambda x: "" if x == "" else rev(x[1:]) + x[0]

print(rev(s))
#--------------------------------------------
def reverse(s):

    if s == "":
        return ""

    return reverse(s[1:]) + s[0]

s = input("Enter string: ")

print(reverse(s))