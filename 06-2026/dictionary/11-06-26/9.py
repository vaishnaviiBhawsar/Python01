'''9.

=========================================
INVENTORY MANAGEMENT SYSTEM
===========================

Store product stock in a dictionary.

stock = 
"Pen":50,
"Pencil":100,
"Eraser":25,
"Marker":10
}

Write a program to:

* Display products having stock less than 30.

Sample Output:
Eraser
Marker

'''
stock = {}

n = int(input("Enter number of products: "))

for i in range(n):
    product = input("Enter product name: ")
    qty = int(input("Enter stock: "))
    stock[product] = qty

print("Products having stock less than 30:")

for product, qty in stock.items():
    if qty < 30:
        print(product)