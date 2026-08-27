'''
63.
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
'''
n=5
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(i):
       if j==0 or j==i-1:
          print("1",end=" ")
       else:
          if i==n-2 :       
             print(i-1,end=" ")
          elif i==n-1:
             print(i-1,end=" ")
          else:
             if i == n:
                if j%2!=0:
                   print(i-1,end=" ")
                else: 
                   print(i+1,end=" ")