#write a python program to swap two variables without third variable
a=30
b=50
print("before swapping:")
print("a:",a)
print("b:",b)

a=a+b
b=a-b
a=a-b

print("after swapping:")
print("a:",a)
print("b:",b)