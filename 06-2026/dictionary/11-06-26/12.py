''' 12.

=========================================
ONLINE FOOD DELIVERY ANALYSIS
=============================

orders = [
"Pizza",
"Burger",
"Pizza",
"Pasta",
"Burger",
"Pizza",
"Pasta"
]

Write a program to:

* Count orders of each food item.
* Find the most ordered item.

Sample Output:
Pizza : 3
Burger : 2
Pasta : 2

Most Ordered : Pizza

---'''

n = int(input("Enter number of items"))
arr = []
for i in range(n):
    food = input("Enter food items")
    arr.append(food) 
print(arr)

c = {}
for food in arr:
    c[food]=c.get(food,0)+1
print(c)

max_count = 0
max_order = ""

for food in c:
    if c[food]> max_count:
        max_count = c[food]
        max_order = food

print("Most order", max_order)











