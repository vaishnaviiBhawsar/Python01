'''problem 2:-   3 marks

Matrix Multiplication

Write a Python program to read two matrices from the user and perform matrix multiplication.

Before multiplying the matrices, check whether multiplication is possible. Matrix multiplication is possible only if
the number of columns in the first matrix is equal to the number of rows in the second matrix.

Requirements
Read the number of rows and columns for the first matrix.
Read all the elements of the first matrix from the user.
Read the number of rows and columns for the second matrix.
Read all the elements of the second matrix from the user.
Check whether matrix multiplication is possible.
If possible, multiply the matrices using nested loops.
Display the resulting matrix.
	
If multiplication is not possible, display:

Matrix multiplication is not possible.'''


row1 = int(input("Enter no of rows: "))
col1 = int(input("Enter no of columns: "))

matrix1 = []

print("Enter elements of first matrix:")

for i in range(row1):
    rows1 =  []

    for j in range(col1):
        rows1.append(int(input()))
    matrix1.append(rows1)

row2 = int(input("Enter no of rows: "))
col2 = int(input("Enter no of columns: "))

matrix2 = []

print("Enter elemnts of second matrix:")

for i in range(row2):
    rows2 =  []

    for j in range(col2):
        rows2.append(int(input()))
    matrix2.append(rows2)

if col1 != row2:
    print("Miltiplication not possible")

else:
    result = []
    for i in range(row1):
        row = []
        for j  in range(col2):
            m3 = 0
            for k in range(col1):
                 m3 = m3 + matrix1[i][k] * matrix2 [k][j]


            row.append(m3)
        result.append(row)
print(result)        


