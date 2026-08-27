'''Assignment 1: Shape Area Calculation

Create a parent class Shape with a method calculateArea() that prints "Area calculation not defined for Shape."

Create subclasses:

Circle that overrides calculateArea() to calculate and print the area of a circle.

Rectangle that overrides calculateArea() to calculate and print the area of a rectangle.

Write a Main class to demonstrate polymorphism using an array of Shape objects.
'''

class Shape:
    def calculateArea(self):
        print("Area calculation not defined for Shape.")

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def calculateArea(self):
        area = 3.14 * self.radius * self.radius
        print("Area of circle:", area)

class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def calculateArea(self):
        area = self.length * self.width
        print("Area of Reactange:", area)

shapes = [
    Shape(),
    Circle(5),
    Rectangle(4,5)
]

for shape in shapes:
    shape.calculateArea()