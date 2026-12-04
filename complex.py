# create a class complex to represent complex numbers,along with overloaded operators + which adds them.

class Complex:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __add__(self, c2):
        return Complex(self.a + c2.a, self.b + c2.b)

    

    def __str__(self):
        return f"{self.a} + {self.b}i"

c1 = Complex(1, 3)
c2 = Complex(7, 8)
print(c1+c2)

    