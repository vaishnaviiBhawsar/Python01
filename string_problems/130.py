#130 Find the maximum occurring word. S = "a b a c a"  Output:a

s = input("Enter string: ")

words = s.split()

unique = []

for i in words:
    if i not in unique:
        unique.append(i)
    
max_count = 0
max_word = "" 

for i in unique:
    count = 0

    for j in words:
        if i == j:
            count += 1

    if count > max_count:
        max_count = count
        max_word = i

print("Maximum occurring word:", max_word)


for i in unique:
    for j in words:
        if i == j:
            count+=1
    
    if count > max_count:
        max_count = count
        max_word = i
