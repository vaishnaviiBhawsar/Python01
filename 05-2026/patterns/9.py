'''9.
   

    1
   10
  101
 1010
10101
'''
    
n = int(input("Enter number:"))
i = 1
while i<=n:
    print()
    space = 1
    while space <= n-i:
        print(" ",end="")
        space = space+1

    j = 1
    while j<=i:
        if j % 2 == 0:
            print("0", end="")
        else:
            print("1", end="")
        j = j+1
   
    i = i+1