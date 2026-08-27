'''4.
Armstrong Number Finder

A digital number analysis system checks for Armstrong numbers within a range.
The user enters starting and ending numbers.
The system finds all Armstrong numbers using nested loops.

Input:
Enter starting number: 1
Enter ending number: 500

Output:
Armstrong Numbers are:
1
153
370
371
407'''


x=int(input("Enter starting number:"))
y=int(input("Enter ending number:"))

print("Armstrong Numbers are:")

for num in range(x,y+1):
    temp = num
    t=len(str(num))
    sum = 0

    while temp>0:              #153>0
        rem = temp % 10        #153%10 =3
        sum = sum+rem**t       #0+3**3  1**3+ 5**3 + 3**3 =1+125+27=153
        temp = temp // 10

    if sum==num:
        print(num)