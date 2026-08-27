'''
45.
    A
   AB
  ABC
 ABCD
ABCDE
'''

n=5

for i in range(1,n+1):
    print()
    for space in range(1,(n-i)+1):
        print(" ",end="")
    for j in range(65,i+65):
     
        print(chr(j),end="")
  