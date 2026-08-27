'''class Product:
    def set(self , id , name , price):
        print("set is called")
        self.id = id
        self.name = name
        self.price = price

    def display(self):
        print("display is called")
        print("id is",self.id)
        print("Name is",self.name)
        print("Price is",self.price)

p1 = Product ()
p1.set(101,"Laptop",3000)
p1.display()
'''
#ADDITION OF TWO NUMBERS USING CLASS AND OBJECT
'''class Addition:
    def set(self , a , b):
        print("set is called")
        self.a = a
        self.b = b

    def add(self):
        print("add is called")
        self.c = self.a + self.b

    def display(self):
        print("display is called")
        return self.c
    
a1 =Addition()
a1.set(10,20)
a1.add()
result = a1.display()
print(result)
'''

class Addition():
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        self.c = self.a + self.b

    def display(self):
        return self.c
    
a1 =Addition(10,20)
a1.add()
result = a1.display()
print(result)
        