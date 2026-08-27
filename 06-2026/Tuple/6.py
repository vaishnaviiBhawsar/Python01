'''
6.

NOTE: using tuple only
An electronics store wants to maintain product information. Since product details should not be modified accidentally,
 each product record is stored as a tuple.

Tuple Format:

(product_id, product_name, price)

Requirements:

Read N product details from the user and store them as tuples in a list.
Display all product details.
Find and display the costliest product.
Find and display the cheapest product.
Calculate and display the average price of all products.
Display all products whose price is greater than ₹50,000.

Test Case:

Input:

Enter number of products: 4

P101 Laptop 65000
P102 Mobile 25000
P103 Television 80000
P104 Tablet 30000

Expected Output:

All Products:
('P101', 'Laptop', 65000)
('P102', 'Mobile', 25000)
('P103', 'Television', 80000)
('P104', 'Tablet', 30000)

Costliest Product:
('P103', 'Television', 80000)

Cheapest Product:
('P102', 'Mobile', 25000)

Average Price:
50000.0

Products Above ₹50,000:
('P101', 'Laptop', 65000)
('P103', 'Television', 80000)

'''

# Read number of products
n = int(input("Enter number of products: "))

products = []

# Read product details and store as tuples
for i in range(n):
    product_id, product_name, price = input().split()
    products.append((product_id, product_name, int(price)))

# Display all products
print("\nAll Products:")
for product in products:
    print(product)

# Find costliest product
costliest = max(products, key=lambda x: x[2])

print("\nCostliest Product:")
print(costliest)

# Find cheapest product
cheapest = min(products, key=lambda x: x[2])

print("\nCheapest Product:")
print(cheapest)

# Calculate average price
total_price = 0
for product in products:
    total_price += product[2]

average_price = total_price / len(products)

print("\nAverage Price:")
print(average_price)

# Display products above ₹50,000
print("\nProducts Above ₹50,000:")
for product in products:
    if product[2] > 50000:
        print(product) 
        