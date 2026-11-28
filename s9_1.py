class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def display(self):
        print("Value:", self.value)


n1 = Number(int(input("Enter first number: ")))
n2 = Number(int(input("Enter second number: ")))

n3 = n1 + n2

print("After addition:")
n3.display()