#147 Decompress a run-length encoded string. S = "a3b2c1" "aaabbc"

s = input("Enter string: ")

result = ""

for i in range(0, len(s), 2):
    ch = s[i]
    count = int(s[i + 1])

    result += ch * count

print(result) 




