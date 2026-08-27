#88 Rearrange a string so that identical characters are at least d distance apart. S = "aaabc", d = 2 "abaca" 

s = input("Enter string: ")
d = int(input("Enter distance: "))

result = ""

while len(s) > 0:

    ch = s[0]
    result += ch

    temp = ""

    count = 0
    for i in s:
        if i == ch and count == 0:
            count += 1
        else:
            temp += i

    s = temp

print("Rearranged String:", result)