import math

class Circle:
    def __init__(self, radius:float=1.0):
        self.__radius = radius

    @property
    def radius(self):
        return self.__radius
    
    @radius.setter
    def radius(self, radius:float=1.0):
        self.__radius = radius

    def area(self):
        return math.pi * pow(self.__radius, 2)
    
    def circleInfo(self):
        print("="*20)
        print(f"Circle [radius: {self.__radius:.2f}, area: {self.area():.2f}]")

class Rectangle:
    def __init__(self, width:float=1.0, height:float=1.0):
        self.__width = width;
        self.__height = height;

    @property
    def width(self):
        return self.__width
    
    @width.setter
    def width(self, width:float=1.0):
        self.__width = width;

    @property
    def height(self):
        return self.__height
    
    @height.setter
    def height(self, height:float=1.0):
        self.__height = height

    def area(self):
        return self.__width * self.__height
    
    def ractangleInfo(self):
        print("="*20)
        print(f"Rectangle [width: {self.__width:.2f}, height: {self.__height:.2f}, area: {self.area():.2f}]")

class Cylinder:
    def __init__(self, radius:float=1.0, length:float=1.0):
        self.__radius = radius
        self.__length = length

    @property
    def radius(self):
        return self.__radius
    
    @radius.setter
    def radius(self, radius:float=1.0):
        self.__radius = radius

    @property
    def length(self):
        return self.__length
    
    @length.setter
    def length(self, length:float=1.0):
        self.__length = length

    def area(self):
        return 2 * math.pi * self.__radius * (self.__radius + self.__length)
    
    def volume(self):
        return math.pi * pow(self.__radius, 2) * self.__length
    
    def cylinderInfo(self):
        print("="*20)
        print(f"Cylinder [radius: {self.__radius:.2f}, length: {self.__length:.2f}, area: {self.area():.2f}, volume: {self.volume():.2f}]")

c = Circle(2)
c.circleInfo()

r = Rectangle(2,4)
r.ractangleInfo()

cy = Cylinder(2, 4)
cy.cylinderInfo()