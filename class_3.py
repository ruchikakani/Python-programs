# Create a classwith a class attribue a; create an object from it and set 'a' directly using object a=0.

class Attribute:

    a = 5

o = Attribute()
o.a = 0

print(o.a) #it assigns value 0 to class attribute for a while but does not change the attribute
print(Attribute.a) #prints class attribute as it is