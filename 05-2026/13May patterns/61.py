'''61.
    A
   ABC
  ABCDE
 ABCDEEF
ABCDEFGHI
'''
n=5
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="") 
    for j in range(65,65+(2*i)-1):
        print(chr(j),end="")