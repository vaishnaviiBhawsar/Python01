'''from abc import ABC
from abc import abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark"

dog = Dog()
print(dog.sound())'''

'''x=10

def my():
    print(x)
    x = 10
my()'''

'''x=10

def my():
    def enc():
        print(x)
    enc()
    x =10
my()'''

class A:
    def add(self,a,b):
        print(a+b)

    def add(self,b,c):
        print(a+b+c)

a = A()
a.add(10,20,10)