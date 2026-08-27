'''11.

=========================================
PRODUCT SALES ANALYSIS
======================

sales = [
"Mobile",
"Laptop",
"Mobile",
"Tablet",
"Laptop",
"Mobile"
]

Write a program to:

* Count sales of each product.
* Display products in sorted order.

Sample Output:
Laptop : 2
Mobile : 3
Tablet : 1

---'''
sales = []

n = int(input("Enter number of sales: "))

print("Enter product one by one:")
for i in range(n):
    product = input()
    sales.append(product)

count = {}

for product in sales:
    if product in count:
        count[product] += 1
    else:
        count[product] = 1

for product in sorted(count):
    print(product, ":", count[product])
    