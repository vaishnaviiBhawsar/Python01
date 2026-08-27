#146 Compress a string using run-length encoding. S = "aaabbc" "a3b2c1"

s = input("Enter string: ")

result = ""
count = 1

for i in range(len(s) - 1):

    if s[i] == s[i + 1]:
        count += 1
    
    else:
        result += s[i] + str(count)
        count = 1
    
result += s[-1] + str(count)

print(result) 


