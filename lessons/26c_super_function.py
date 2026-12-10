# super() = Function used in a child class to call methods from a parent class (superclass). It allows you to extend the functionality of the inherited methods.

class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled

    def describe(self):
        print(f'It is {self.color} and {"filled" if self.filled else "not filled"}.')

class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled)
        self.radius = radius

    def describe(self):
        super().describe()
        print(f'It is a circle with an area of {3.14 * self.radius}cm^2')


class Square(Shape):
    def __init__(self, color, filled, width):
        super().__init__(color, filled)
        self.width = width

    def describe(self):
        super().describe()
        print(f'It is a square with an area of {self.width ** 2}cm^2')

class Triangle(Shape):
    def __init__(self, color, filled, width, height):
        super().__init__(color, filled)
        self.width = width
        self.height = height

    def describe(self):
        super().describe()
        print(f'It is a triangle with an area of {self.width * self.height / 2}cm^2')


circle = Circle("red", True, 5)
square = Square("blue", False, 6)
triangle = Triangle("green", True, 7, 8)

print(f'Circle color: {circle.color}')
print(f'Circle filled: {circle.filled}')
print(f'Circle radius: {circle.radius}cm')

print(f'Square color: {square.color}')
print(f'Square filled: {square.filled}')
print(f'Square width: {square.width}cm')

print(f'Triangle color: {triangle.color}')
print(f'Triangle filled: {triangle.filled}')
print(f'Triangle width: {triangle.width}cm')
print(f'Triangle height: {triangle.height}cm')

circle.describe()
square.describe()
triangle.describe()