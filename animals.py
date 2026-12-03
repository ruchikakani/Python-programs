# create a class Pets from a class Animals and further create a class Dog from Pets. Add a method bark to class Dog. 

class Animals:

    def show(self):
        print("This is an Animal class.It contains information about some animals.")

class Pets(Animals):

    def sound(self):
        print("Pets makes sound.")

class Dog(Pets):

    def bark(self):
        print("Dog barks.")         

d = Dog()
d.show()
d.sound()
d.bark()
