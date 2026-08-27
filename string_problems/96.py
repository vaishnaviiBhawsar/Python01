#96 Find the second most frequent word. S = "a b a c b" c'

s = input("Enter string: ")

words = s.split()

unique = []
counts = []

for i in words:
    if i not in unique:
        unique.append(i)

for i in unique:
    count = 0
    for j in words:
        if i == j:
            count += 1
    counts.append(count)

first = max(counts)

second = -1
for i in counts:
    if i < first and i > second:
        second = i

if second == -1:
    print("No second most frequent word")
else:
    for i in range(len(unique)):
        if counts[i] == second:
            print("Second most frequent word:", unique[i])
            break