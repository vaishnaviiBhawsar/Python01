#150 Find the lexicographically next permutation of a string. S = "abc" "acb"

s = input("Enter string")

arr = list(s)

i = len(arr)-2

while i>=0 and arr[i] >= arr[i+1]:
    i-=1

if i == -1:
    print("no permutaion")

else:

    j = len(arr)-1

    while arr[j]<= arr[i]:
        j-=1

    arr[j],arr[i]= arr[i],arr[j]

    arr[i+1:] = reversed(arr[i+1:])

    print("Next Permutation","".join(arr))

    