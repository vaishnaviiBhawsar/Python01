'''76.
   1
  12
 123
1234
 123
  12
   1
'''
n=5
for i in range(1,n+1):
     print()
     for space in range(n-i):
         print(" ",end="")
     for j in range(1,i):
         print(j,end="") 
for i in range(n-1,0,-1):
     print()
     for space in range(n-i):
         print(" ",end="")
     for j in range(1,i):
         print(j,end="")
   
     