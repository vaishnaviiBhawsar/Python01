'''107 Check if a string is a pangram (contains every letter). S = "The quick brown fox jumps over the lazy dog" TRUE
 '''
s = input("enter string: ").lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"

f = True

for ch in alphabet:

    if ch not in s:
        f = False
        break

if f:
    print("TRUE")
else:
    print("FALSE")
