#Single inheritance
'''class Parent:
    def fun1(self):
        print("this is fun1 from parent")
    
class Child(Parent):
    def fun2(self):
        print("This is fun2 from parent")

obj = Child()
obj.fun1()
obj.fun2()'''


'''class Person:
    def __init__(self,name):
        self.name = name

class Employee(Person):
    def showrole(self):
        print(self.name ,"is a employee")

obj = Employee("Vaishnavi")
obj.showrole()
'''

'''class Grandparent:
    def fun1 (self):
        print("Fun 1 from parent")

class Parent(Grandparent):
    def fun2 (self):
        print("fun 2 from parent")

class Child (Parent):
    def fun3 (self):
        print("fun 3 from parent")

obj = Child()
obj.fun1()
obj.fun2()
obj.fun3()
'''

'''class Person:
    def __init__(self):
        print("Person constructor is called")

class Child:
    def __init__(self):
        print("child constructor is called")

obj = Child()
'''

'''class Person:
    def __init__(self):
        print("Parent constructor is called")

class Child(Person):
    def __init__(self):
        super().__init__()
        print("child constructor is called")

obj =Child()'''

'''
class Person:
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address = address
        print("person method is called")

class Employee(Person):                                                                                                                                                                                                            
    def __init__ (self,name ,age,address,salary):
        super().__init__(name,age,address)
        self.salary= salary
        print("Employee constructor is called")

emp = Employee("Vaishnavi",20,"Indore",80000)
print(emp.name)
print(emp.age)
print(emp.address)
print(emp.salary)'''

'''
class Person:
    def show(self):
        print("Person Method")

class Child(Person):
    def show(self):
         super().show()
         print("Child Method")

c = Child()
c.show()'''

from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):
    def __init__(self,amount):
        self.amount = amount

    def pay(self,amount):
        print("this amount is upi",self.amount)


class Netbanking(Payment):
    def __init__(self,amount):
        self.amount = amount

    def pay(self,amount):   
        print("this amount is Netbanking",self.amount)

class Credit(Payment):
    def __init__(self,amount):
         self.amount = amount

    #def pay(self,amount):
     #   print("This amount is credit card:",self.amount)


obj = UPI(5000)
obj.pay(5000)

obj1 = Netbanking(10000)
obj1.pay(10000)

obj2 = Credit(2000)
obj2.pay(2000)







    