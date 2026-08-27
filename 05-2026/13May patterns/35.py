
'''
35.
ABCDE
A  D
A C
AB
A
'''
n=int(input("Enter N="))

for i in range(n,0,-1):
     print()
     for j in range(65,n+65):
          if j==65 or i==n or i==j-64:
              print(chr(j),end="")
          else:
              print(" ",end="")