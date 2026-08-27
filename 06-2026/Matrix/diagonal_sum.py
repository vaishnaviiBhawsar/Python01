r = int(input("Enter num of rows"))
c = int(input("Enter num of columns"))
matrix = []


for i in range(r):
    row = []
    for j in range(c):
      x = int(input("enter elemnts"))
      row.append(x)
    matrix.append(row)

print("\n matrix:")

for i in range(r):
   for j in range(c):
      print(matrix[i][j],end = " ")
   print()

if r != c:
   print("Diagonal sum not possible")

else:  
    sum = 0
    for i in range(len(matrix)):
       sum = sum + matrix[i][i]
    print("Sum of diagonal elemnts is",sum)
      
   