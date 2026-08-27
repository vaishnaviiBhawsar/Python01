#WAP for power function using recursion
'''
def pow (b,p):
    if p == 0:
        return 1
    return b*pow(b,p-1)

def main():
    x = pow(2,5)
    print(x)
main()
'''

#fact of num

'''def fact(n):
    if n == 1:
        return 1
    return n * fact(n-1)

def main():
    x = fact(5)
    print(x)

main()'''

#WAP to sum of n natural num using recursion

def fact(n):
    if n == 0:
        return 0
    return n+fact(n-1)

def main():
    n = int(input("enter number"))
    x = fact(n)
    print(x)

main()
     