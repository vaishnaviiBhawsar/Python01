'''
1.

=========================================
ONLINE SHOPPING CART
====================

A shopping website stores purchased products in a dictionary where:
Key = Product Name
Value = Quantity Purchased

Write a program to:

* Accept a dictionary from the user.
* Calculate and display the total quantity of products purchased.

Sample Input:
{"Laptop":2,"Mouse":3,"Keyboard":1}

Sample Output:
Total Quantity = 6
'''

p = eval(input("enter dictionary"))

total = 0

for v in p.values():
    total = total + v

print("Total Quantity =", total)

''' 
#another way

p = {"laptop":2, "mouse":3, "keyboard":1}

print("Total Quantity =", sum(p.values()))
'''
