#111 Check if a string can be rearranged into a palindrome. S = "aabbc" TRUE

s = input("Enter string: ")

checked = ""
odd = 0

for i in s:

    if i not in checked:

        count = 0

        for j in s:
            if i == j:
                count += 1

        if count % 2 != 0:
            odd += 1

        checked += i

if odd <= 1:
    print("TRUE")
else:
    print("FALSE")