'''The abc module is a built-in Python module. "
"It is used to create Abstract Base Classes and abstract methods. "
"Like collections, it is part of Python's standard library, so we only need to import it.'''


from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car starts with key")

class Bike(Vehicle):

    def start(self):
        print("Bike starts with self-start")

c = Car()
c.start()

b = Bike()
b.start()