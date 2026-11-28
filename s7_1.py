class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def is_square(self):
        return self.length == self.width

    def scale(self, factor):
        self.length *= factor
        self.width *= factor


r = Rectangle(10, 5)

print("Area of Rectangle : ", r.area())
print("Perimeter of Rectangle : ", r.perimeter())
print("Is Square of Rectangle : ", r.is_square())

r.scale(2)

print("After Scaling:")
print("Length of Rectangle : ", r.length)
print("Width of Rectangle : ", r.width)
print("Area of Rectangle : ", r.area())
print("Perimeter of Rectangle : ", r.perimeter())