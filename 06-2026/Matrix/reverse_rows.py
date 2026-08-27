r = int(input("enter num of rows"))
c = int(input("enter num of columns"))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        x = int(input("enter elemnts"))
        row.append(x)
    matrix.append(row)
'''
for i in matrix:
    i.reverse()
print("\n matrix after reverse")
for i in range(r):
    for j in range(c):
        print(matrix[i][j],end=" ")
    print()
'''

for i in matrix:
    print(i[::-1])


