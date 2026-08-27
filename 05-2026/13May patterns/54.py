'''54.
11111
 2222
  333
   44
    5
'''

n = 5

for i in range(1, n + 1):
    print()

    for space in range(i - 1):
        print(" ", end="")


    for j in range(n - i + 1):
        print(i, end="")