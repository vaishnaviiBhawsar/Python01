'''ASSIGNMENT 3: Online Shopping System (Hierarchical Inheritance)
Scenario
An e-commerce company sells multiple categories of products.
Create a base class Product.
Common Details
Product ID
Product Name
Price
Derived Classes
Electronics
Brand
Warranty
Clothing
Size
Fabric Type
Grocery
Expiry Date
Weight
Functional Requirements
========== Online Shopping ==========
1. Add Electronics Product
2. Add Clothing Product
3. Add Grocery Product
4. Display Electronics
5. Display Clothing
6. Display Grocery
7. Exit

Sample Input
Choice : 1

Product ID : 501
Product Name : Laptop
Price : 65000

Brand : Dell
Warranty : 2 Years
Sample Output
Electronics Product

Product ID : 501
Product Name : Laptop
Brand : Dell
Warranty : 2 Years
Price : ₹65000'''

electronics = []
clothings = []
grocerys = []

class Product:
    def __init__(self,id,name,price):
        self.id = id
        self.name = name
        self.price = price

class Electronics(Product):
    def __init__(self,id,name,price,brand,warranty):
        super().__init__(id,name,price)
        self.brand = brand
        self.warranty = warranty


class Clothing(Product):
    def __init__(self,id,name,price,size,fabric):
        super().__init__(id,name,price)
        self.size = size
        self.fabric = fabric

class Grocery(Product):
    def __init__(self,id,name,price,expiry,weight):
        super().__init__(id,name,price)
        self.expiry = expiry
        self.weight = weight


def product():
    id = input("Enter Product id: ")
    name= input("Enter Product name: ")
    price = int(input("Enter Product Price: "))

    return id,name,price


def electronic():

    id,name,price = product()

    brand = input("Enter Product brand: ")
    warranty = input("Enter product warranty in years: ")

    e = Electronics(id,name,price,brand,warranty)
    electronics.append(e)

    
def clothing():
    id,name,price = product()
    size = input("Enter cloth size (S,M,L,XL,XXL): ")
    fabric = input("Enter fabric type: ")

    c = Clothing(id,name,price,size,fabric)

    clothings.append(c)


def grocery():
    id,name,price = product() 
    expiry = input("Enter expiry date(dd/mm/yyyy): ")
    weight = int(input("Enter product weight: "))

    g = Grocery(id,name,price,expiry,weight)

    grocerys.append(g)


def display_electronics():

    if len(electronics)==0:
        print("No Electronic Prduct Found")
        return
    
    for e in electronics:
    
        print("\nElectronic Product")
        print("Product ID :", e.id)
        print("Product Name : ", e.name)
        print("Brand : ",e.brand)
        print("Warranty :", e.warranty)
        print("Price : ", e.price)

def display_clothings():

    if len(clothings)==0:
        print("No Clothing Prduct Found")
        return
    
    for c in clothings:

        print("\nClothing Product")
        print("Product ID : ", c.id)
        print("Product Name : ", c.name)
        print("Price : ", c.price)
        print("Size: ",c.size)
        print("Fabric Type: ",c.fabric)


def display_grocery():
    if len(grocerys)==0:
        print("No Grocery Prduct Found")
        return
            
    for g in grocerys:

        print("\nGrocery Product")
        print("Product ID : ", g.id)
        print("Product Name : ", g.name)
        print("Price : ", g.price)
        print("Expiry Date: ",g.expiry)
        print("Weight: ",g.weight)
  

def main():

    while True:

        print("""\n========== Online Shopping ==========
        1. Add Electronics Product
        2. Add Clothing Product
        3. Add Grocery Product
        4. Display Electronics
        5. Display Clothing
        6. Display Grocery
        7. Exit""")

        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            electronic()

        elif choice == 2:
            clothing()

        elif choice == 3:
            grocery()

        elif choice == 4:
            display_electronics()

        elif choice == 5:
            display_clothings()

        elif choice == 6:
            display_grocery()

        elif choice == 7:
            print("Exiting Program")
            break

        else:
            print("Invalid choice")

main()

       

