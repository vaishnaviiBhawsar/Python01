r1= int(input("enter num of row matrix1"))
c1= int(input("enter num of column of matrix1"))

matrix1 = []

for i in range(r1):
    row=[]
    for j in range(c1):
        x = int(input("Enter elemnts"))
        row.append(x)
    matrix1.append(row)


r2= int(input("enter num of row matrix 2"))
c2= int(input("enter num of column of matrix 2"))

matrix2 = []

for i in range(r2):
    row=[]
    for j in range(c2):
        x = int(input("Enter elemnts"))
        row.append(x)
    matrix2.append(row)
    

if c1!=r2:
    print("multiplication not possible")

else:
    result = []
    for i in range(r1):
        row = []
        for j in range(c2):
            row.append(0)
        result.append(row)

    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] = result[i][j] + matrix1[i][k] * matrix2[k][j]

    print("\nmatrix1:")
    for i in range(r1):
        for j in range(c1):
            print(matrix1[i][j],end=" ")
        print()

    print("\nmatrix2:")
    for i in range(r2):
        for j in range(c2):
            print(matrix2[i][j],end=" ")
        print()

print("\nresult",result)

                