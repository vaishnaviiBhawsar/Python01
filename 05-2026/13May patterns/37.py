'''
37.
55555
4  4
3 3
22
1
'''
n=int(input("enter N="))
for i in range(n,0,-1):
     print()
     for j in range(1,i+1):
         if i==n or j==i or j==1:
             print(i,end="")
         else:
             print(" ",end="")