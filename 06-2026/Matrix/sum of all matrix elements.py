r = int(input("enter num of rows"))
c = int(input("enter num of columns"))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        x = int(input("enter elemnts"))
        row.append(x)
    matrix.append(row)

sum = 0

print("Elemnts are:",matrix)

for i in matrix:
    for j in i:
        sum = sum +j

print("sum of all matrix elemnts :", sum)
