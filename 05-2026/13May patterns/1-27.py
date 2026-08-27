''' 1. *****
n=int(input("enter the number"))
for i in range(n+1):
    print("*",end="")

2.
*
*
*
*
*

n=int(input("enter the number"))
for i in range(n+1):
    print("*")

3.
   *
     *
       *
	 *
 	   *


n=int(input("enter the number"))
for i in range(n+1):
    print()
    for space in range(0,i+1):
        print(" ",end="")
    print("*")

4.
*****
*****
*****
*****
*****

n=int(input("enter the number"))
for i in range(n+1):
    print()
    for j in range(1,n+1):
        print("*",end="")

5.
12345
12345
12345
12345
12345


n=int(input("enter the number"))
for i in range(n+1):
    print()
    for j in range(1,n+1):
        print(j,end="")
6.
11111
22222
33333
44444
55555


n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,n+1):
        print(i,end="")

7.

1
00
111
0000
11111


n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        if i%2==0:
           print("0",end="")
        else:
           print("1",end="")


8.
           
*
**
***
****
*****

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print("*",end="")

9.

1
12
123
1234
12345

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(j,end="")
10.
1
22
333
4444
55555

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(i,end="")
11.
A
AB
ABC
ABCD
ABCDE

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(65,65+i):
        print(chr(j),end="")

12. 
a
ab
abc
abcd
abcde


n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(97,97+i):
        print(chr(j),end="")

13.
1
01
101
0101
10101

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
      if i%2==0 :
          if j%2!=0:
              print("0",end="")
          else:
                print("1",end="")     
      else:
          if j%2==0:
            print("0",end="")
          else:
             
            print("1",end="")
14.

1
23
456
78910


n=int(input("enter the number"))
k=1
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(k,end="")
        k+=1

15.

A
BB
CCC
DDDD
EEEEE

n=int(input("enter the number"))

for i in range(65,n+65):
    print()
    for j in range(65,i+1):
        print(chr(i),end="")

16.
a
bc
def
ghij
klmno

n=int(input("enter the number"))
k=97
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(chr(k),end="")
        k=k+1

17.

*
##
***
####
*****


n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
       if i%2!=0:
        print("*",end="")
       else:
        print("#",end="")
18
1
10
101
1010
10101

n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        if j%2!=0:
              print("1",end="")
        else:
                print("0",end="")     
      
19.

* *
*   *
*    *
*     *
* * * * *


n= int(input("Enter number: "))

for i in range(1, n + 1):

    for j in range(1, n + 1):

        if j == 1 or i == n or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
   
20.
1
12
1 3
1  4
12345


n= int(input("Enter number: "))

for i in range(1, n + 1):
    print()
    for j in range(1, n + 1):

        if j == 1 or i == n or j == i:
            print(j, end="")
        else:
            print(" ", end="")

   
21.
1
22
3 3
4  4
55555

n= int(input("Enter number: "))

for i in range(1, n + 1):
    print()
    for j in range(1, n + 1):

        if j == 1 or i == n or j == i:
            print(i, end="")
        else:
            print(" ", end="")
22.

A
AB
A C
A  D
ABCDE
n= int(input("Enter number: "))

for i in range(1, n + 1):
    print()
    for j in range(65, n + 65):

        if j == 65 or i == n or j == i+64:
            print(chr(j), end="")
        else:
            print(" ", end="")

23.
a
bc
d f
g  j
klmno


n= int(input("Enter number: "))
k=97
for i in range(1, n + 1):
    print()
    for j in range(1, i + 1):

        if j == 1 or i == n or j ==i:
            print(chr(k), end="")
          
        else:
            print(" ", end="")
           
        k+=1

24.
*
**
*@*
*@@*
*****

n= int(input("Enter number: "))
for i in range(1, n + 1):
    print()
    for j in range(1, i + 1):

        if j == 1 or i == n or j ==i:
            print("*", end="")
          
        else:
            print("@", end="")
           
 25.
  
   
5
54
543
5432
54321


n= int(input("Enter number: "))
for i in range(1, n + 1):
    print()
    k=5
    for j in range(1, i + 1):
       print(k,end="") 
       k-=1
 
26.
*
*#
*#*
*#*#
*#*#*

n= int(input("Enter number: "))
for i in range(1, n + 1):
    print()
   
    for j in range(1, i + 1):
      if j%2==0:
   
         print("#",end="") 
      else:
         print("*",end="")


27.

1
10
1 1
1  0
10101


n= int(input("Enter number: "))
for i in range(1, n + 1):
    print()
   
    for j in range(1, i + 1):
      if j==i or j==1 or i==n:
          if j%2==0:
              print("0",end="") 
          else:
              print("1",end="")
      else:
         print(" ",end="")






