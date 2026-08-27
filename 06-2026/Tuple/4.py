'''QUESTION 4: ONLINE SHOPPING ORDERS
==================================

An online shopping company stores customer orders using NamedTuple.

Fields:
order_id, customer_name, product_name, amount

Requirements:

1. Read N order records from the user and store them in a list of NamedTuples.

---

2. Display all order details.

---

3. Find and display the order having the highest amount.

---

4. Calculate and display total sales.

---

5. Count the number of orders whose amount is greater than ₹10,000.

---

Test Case:

Input:
Enter number of orders: 5

O101 Rahul Laptop 55000
O102 Priya Mouse 800
O103 Amit Mobile 25000
O104 Neha Keyboard 1500
O105 Rakesh TV 45000

Expected Output:
Highest Value Order:
O101 Rahul Laptop 55000

Total Sales:
127300

Orders Above ₹10,000:
3

=====================================================================
'''
from collections import namedtuple

# Create NamedTuple
Order = namedtuple("Order", ["order_id", "customer_name", "product_name", "amount"])

# Read number of orders
n = int(input("Enter number of orders: "))

orders = []

# Read order records
for i in range(n):
    order_id = input("Enter Order ID: ")
    customer_name = input("Enter Customer Name: ")
    product_name = input("Enter Product Name: ")
    amount = float(input("Enter Amount: "))

    orders.append(Order(order_id, customer_name, product_name, amount))

# Display all orders
print("\nAll Order Details:")
for order in orders:
    print(order.order_id, order.customer_name,
          order.product_name, order.amount)

# Find highest value order
highest_order = max(orders, key=lambda x: x.amount)

print("\nHighest Value Order:")
print(highest_order.order_id,
      highest_order.customer_name,
      highest_order.product_name,
      highest_order.amount)

# Calculate total sales
total_sales = sum(order.amount for order in orders)

print("\nTotal Sales:")
print(total_sales)

# Count orders above ₹10,000
count = 0
for order in orders:
    if order.amount > 10000:
        count += 1

print("\nOrders Above ₹10,000:")
print(count)