
'''151 Find the lexicographically previous permutation of a string. S = "acb" "abc"'''

s = input("Enter string: ")

arr = list(s)

i = len(arr) - 2

while i >= 0 and arr[i] <= arr[i + 1]:
    i -= 1

if i == -1:
    print("No previous permutation")
else:
    j = len(arr) - 1 

    while arr[j] >= arr[i]:
        j -= 1

    arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1:] = reversed(arr[i + 1:])

    print("Previous Permutation =", "".join(arr))


