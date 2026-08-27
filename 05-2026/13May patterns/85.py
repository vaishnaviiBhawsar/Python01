'''
85.
    1
    2
    3
    4
123454321
    4
    3
    2
    1
'''

n = 5

for i in range(1, n + 1):
    print()

    if i < n:
        for space in range(n - 1):
            print(" ", end="")
        print(i)

    else:
        for j in range(1, n + 1):
            print(j, end="")
        for j in range(n - 1, 0, -1):
            print(j, end="")

for i in range(n - 1, 0, -1):
    print()
    for space in range(n - 1):
        print(" ", end="")
    print(i)