# Write a class Calculator capable of finding square,cube and square root of a number.

import math

class Calculator:
    
    def __init__(self, num):
        self.num = num

    def calculations(self):
    
        square = self.num * self.num
        square_root = math.sqrt(self.num)
        cube = self.num * self.num * self.num

        print("Square: ", square)
        print("Square_root: ", square_root)
        print("Cube: ", cube)

c1 = Calculator(25)
c1.calculations()