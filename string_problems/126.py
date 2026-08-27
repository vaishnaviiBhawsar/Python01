#126 Print all anagrams of a string. S = "cat" "cat, cta, act, atc, tca, tac"


s = input("Enter string: ")

a = list(s)
n = len(a)

for i in range(n):
    for j in range(n):
        for k in range(n):
            if i != j and j != k and i != k:
                print(a[i] + a[j] + a[k]) 

