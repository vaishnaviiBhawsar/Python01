'''
43.
    1
   22
  333
 4444
55555
'''
n=5
for i in range(1,n+1):
    print()
    for space in range(1,(n-i)+1):
        print(" ",end="")
    for j in range(1,i+1):
        print(i,end="")